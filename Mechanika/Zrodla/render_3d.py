"""Render both sides of one KiCad PCB with its populated models and mounted bracket."""
import argparse
import os
import re
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, PngImagePlugin

root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("board", type=Path, help="KiCad .kicad_pcb file to render")
parser.add_argument("--models", type=Path, help="KiCad 10 packages3D directory")
parser.add_argument("--output", type=Path, default=root / "Dokumentacja" / "3D")
args = parser.parse_args()
board = args.board.resolve(strict=True)
source = board.read_text()
env = os.environ.copy()
if args.models:
    env["KICAD10_3DMODEL_DIR"] = str(args.models.resolve(strict=True))
model_root = env.get("KICAD10_3DMODEL_DIR")
if not model_root:
    default = Path("/usr/share/kicad/3dmodels")
    if not default.is_dir():
        parser.error("Pass --models with the path to the installed KiCad 10 3D model library.")
    model_root = str(default)
    env["KICAD10_3DMODEL_DIR"] = model_root
models = set(re.findall(r'\(model "([^"]+)"', source))
for name in sorted(models):
    path = name.replace("${KIPRJMOD}", str(board.parent))
    path = path.replace("${KICAD10_3DMODEL_DIR}", model_root)
    if not Path(path).is_file():
        parser.error(f"Missing component model: {path}")

args.output.mkdir(exist_ok=True, parents=True)
with tempfile.TemporaryDirectory() as work:
    framed = {}
    for side, angles in (("top", "16,-24,0"), ("bottom", "16,-14,0")):
        path = Path(work) / (side + ".png")
        subprocess.run(["kicad-cli", "pcb", "render", "--quality", "high",
                        "--width", "3000", "--height", "2400", "--side", side,
                        "--rotate=" + angles, "--zoom", "0.85", "--background", "transparent",
                        "--output", str(path), str(board)], env=env, check=True)
        with Image.open(path) as image:
            rgba = image.convert("RGBA")
            bounds = rgba.getchannel("A").getbbox()
            if not bounds or min(bounds[0], bounds[1], rgba.width - bounds[2], rgba.height - bounds[3]) < 2:
                raise ValueError(f"{side}: board, bracket or shadow exceeds the camera frame")
            framed[side] = rgba.crop(bounds)
    # Centre both views on identical canvases without changing their relative scale.
    margin = 96
    size = (max(im.width for im in framed.values()) + 2 * margin,
            max(im.height for im in framed.values()) + 2 * margin)
    for side, im in framed.items():
        page = Image.new("RGB", size, (244, 246, 248))
        page.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2), im.getchannel("A"))
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("Source", board.name)
        metadata.add_text("Side", side)
        output = args.output / f"{board.stem}_{side}.png"
        page.save(output, pnginfo=metadata)
        print(output)
