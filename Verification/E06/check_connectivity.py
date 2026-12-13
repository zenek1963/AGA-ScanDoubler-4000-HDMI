"""Check electrical pad names, Quartus assignments and fixed four-layer geometry."""
import json
import re
import subprocess
import tempfile
from pathlib import Path
from xml.etree import ElementTree

import pcbnew

root = Path(__file__).resolve().parents[2]
board = pcbnew.LoadBoard(str(root / "KiCad/RetroZen_A4000D_HDMI_E06.kicad_pcb"))
fps = {f.GetReference(): f for f in board.GetFootprints()}
errors = []
count = 0
with tempfile.TemporaryDirectory() as work:
    name = Path(work) / "card.xml"
    subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml",
                    "-o", str(name), str(root / "Elektronika/HDMI_TMDS.kicad_sch")], check=True)
    sch = {}
    for net in ElementTree.parse(name).findall(".//nets/net"):
        label = net.get("name")
        for node in net.findall("node"):
            sch[node.get("ref"), node.get("pin")] = label
    for ref, fp in fps.items():
        for pad in fp.Pads():
            target = sch.get((ref, pad.GetNumber()), "")
            actual = pad.GetNetname()
            if target.startswith("unconnected-") and not actual:
                continue
            if actual != target:
                errors.append([ref, pad.GetNumber(), actual, target])
            if actual:
                count += 1
qsf = (root / "FPGA/Quartus/card_e06/card_e06.qsf").read_text()
pins = re.findall(r"^set_location_assignment PIN_(\d+) -to [{]([^}]+)}", qsf, re.M)
assert len(pins) == len({pad for pad, _ in pins}) == len({net for _, net in pins}) == 87
for number, port in pins:
    net = fps["U1"].FindPadByNumber(number).GetNetname().lstrip("/")
    if net.startswith("SDR_"):
        expected = "sdram_" + net[4:].lower()
        expected = {"sdram_dqml": "sdram_dqm[0]", "sdram_dqmh": "sdram_dqm[1]",
                    "sdram_clk_src": "sdram_clk"}.get(expected, expected)
        expected = re.sub(r"(dq|ba|dqm|a)(\d+)$", r"\1[\2]", expected)
    elif re.fullmatch(r"AGA_[RGB][0-7]", net):
        expected = "aga_rgb[%d]" % ("BGR".index(net[4])*8 + int(net[5]))
    elif re.fullmatch(r"TX_D\d+", net):
        expected = "tx_d[%s]" % net[4:]
    else:
        expected = net.lower()
    if expected != port:
        errors.append(["U1/Quartus", number, port, expected])
assert board.GetCopperLayerCount() == 4
if errors:
    raise SystemExit(json.dumps(errors, indent=2))
print(f"Verified {count} assigned PCB pads and {len(pins)} Quartus locations on a four-layer board.")
