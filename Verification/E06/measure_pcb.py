"""Measure the routed transmitter board from the KiCad source. Dimensions in millimetres."""
from collections import Counter
import json
from pathlib import Path
import pcbnew as k

root = Path(__file__).resolve().parents[2]
board = k.LoadBoard(str(root / "KiCad/RetroZen_A4000D_HDMI_E06.kicad_pcb"))
copper = list(board.GetTracks())
via_sizes = Counter((x.GetWidth(k.F_Cu), x.GetDrillValue()) for x in copper if isinstance(x, k.PCB_VIA))
signal_layers = Counter(x.GetLayerName() for x in copper if not isinstance(x, k.PCB_VIA))
assert board.GetCopperLayerCount() == 4 and not signal_layers["In1.Cu"]
pairs = {}
for pair in ("D2", "D1", "D0", "CLK"):
    limbs = {}
    for polarity in ("P", "N"):
        net = "/TMDS_" + pair + "_" + polarity
        segs = [o for o in copper if o.GetNetname() == net]
        vias = [o for o in segs if isinstance(o, k.PCB_VIA)]
        assert len(vias) == 1
        traces = [o for o in segs if not isinstance(o, k.PCB_VIA)]
        assert all(o.GetLayer() in (k.F_Cu, k.B_Cu) for o in traces)
        limbs[polarity] = {
            "main_F_mm": round(sum(o.GetLength() for o in traces if o.GetLayer() == k.F_Cu)/1e6, 4),
            "ESD_B_tap_mm_excluding_barrel": round(sum(o.GetLength() for o in traces if o.GetLayer() == k.B_Cu)/1e6, 4),
        }
    limbs["main_length_difference_mm"] = round(abs(limbs["P"]["main_F_mm"] - limbs["N"]["main_F_mm"]), 4)
    pairs[pair] = limbs
info = {
    "footprints_including_mechanical": len(list(board.GetFootprints())),
    "thickness_mm": board.GetDesignSettings().GetBoardThickness()/1e6,
    "layers": board.GetCopperLayerCount(),
    "via_diameter_drill_mm_counts": {f"{d/1e6:.2f}/{h/1e6:.2f}": n for (d,h),n in sorted(via_sizes.items())},
    "track_segments": dict(signal_layers),
    "TMDS": pairs,
    "SDRAM_trace_copper_mm_without_barrels": {
        s: round(sum(o.GetLength() for o in copper if o.GetNetname() == s and not isinstance(o,k.PCB_VIA))/1e6, 3)
        for s in sorted({o.GetNetname() for o in copper if o.GetNetname().startswith("/SDR_")})
    },
}
print(json.dumps(info, indent=2))
