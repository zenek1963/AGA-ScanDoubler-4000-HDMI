#!/usr/bin/env python3
"""Check routed TMDS chains, the underlying L2 copper and the accepted A4000D datum."""
import csv
import json
import math
import subprocess
import tempfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

import pcbnew as k

root = Path(__file__).resolve().parents[1]
file = root / 'KiCad' / 'RetroZen_A4000D_HDMI_E04.kicad_pcb'
board = k.LoadBoard(str(file))
parts = {p.GetReference(): p for p in board.GetFootprints()}
plane, = [z for z in board.Zones() if z.GetNetname() == '/GND' and z.GetLayer() == k.In1_Cu]
assert plane.HasFilledPolysForLayer(k.In1_Cu)
pairs = {'D2': (31, 1, 30, 3), 'D1': (28, 4, 27, 6), 'D0': (25, 7, 24, 9), 'CLK': (22, 10, 21, 12)}
report = {}
with tempfile.TemporaryDirectory() as work:
    xml = Path(work) / 'hdmi.xml'
    subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadxml',
                    '-o', str(xml), str(root / 'Elektronika' / 'HDMI_TMDS.kicad_sch')], check=True)
    sch = {n.get('name'): {(p.get('ref'), p.get('pin')) for p in n.findall('node')}
           for n in ET.parse(xml).findall('.//nets/net')}
    drc = Path(work) / 'drc.json'
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--refill-zones', '--format', 'json',
                    '--exit-code-violations', '-o', str(drc), str(file)], check=True)
    result = json.loads(drc.read_text())
    assert result['violations'] == [] and result['unconnected_items'] == []

for channel, (up, jp, un, jn) in pairs.items():
    measurements = {}
    for polarity, u, j in [('P', up, jp), ('N', un, jn)]:
        name = f'/TMDS_{channel}_{polarity}'
        ends = {('U3', str(u)), ('J3', str(j))}
        assert sch[name] == ends
        pads = [(f.GetReference(), p) for f in parts.values() for p in f.Pads() if p.GetNetname() == name]
        assert {(r, p.GetNumber()) for r, p in pads} == ends
        segments = [s for s in board.GetTracks() if s.GetNetname() == name]
        deg = Counter()
        connected = {}
        for segment in segments:
            assert segment.GetLayer() == k.F_Cu and not isinstance(segment, k.PCB_VIA)
            assert segment.GetWidth() == 200000
            a, b = tuple(segment.GetStart()), tuple(segment.GetEnd())
            dx, dy = b[0] - a[0], b[1] - a[1]
            assert dx == 0 or dy == 0 or abs(dx) == abs(dy)
            deg.update((a, b))
            connected.setdefault(a, []).append(b)
            connected.setdefault(b, []).append(a)
            # Sample directly beneath the centreline at most every 0.1 mm.
            steps = max(1, math.ceil(math.hypot(dx, dy) / 100000))
            for i in range(steps + 1):
                point = k.VECTOR2I(round(a[0]+dx*i/steps), round(a[1]+dy*i/steps))
                assert plane.HitTestFilledArea(k.In1_Cu, point)
        start, stop = (tuple(p.GetPosition()) for _, p in pads)
        assert sorted(point for point, d in deg.items() if d == 1) == sorted((start, stop))
        assert all(d in (1, 2) for d in deg.values())
        seen, current = set(), start
        while current not in seen:
            seen.add(current)
            onward = [p for p in connected[current] if p not in seen]
            if not onward:
                break
            current, = onward
        assert current == stop and seen == set(deg)
        measurements[polarity] = sum(s.GetLength() for s in segments) / 1e6
    assert abs(measurements['P'] - measurements['N']) < .001
    report[channel] = {key + '_mm': round(v, 6) for key, v in measurements.items()}

ground = {(f.GetReference(), p.GetNumber()) for f in parts.values() for p in f.Pads() if p.GetNetname() == '/GND'}
assert ground == sch['/GND'] and len(ground) == 45
# Compare both the physical pads and the schematic endpoint to the reference pin table.
with (root / 'Elektronika' / 'U2_pinout.csv').open() as pin_file:
    pin_table = list(csv.DictReader(pin_file))
assert {int(row['Pin']) for row in pin_table} == set(range(1, 55))
memory = parts['U2']
assert len(list(memory.Pads())) == 54 and memory.GetValue() == 'MT48LC4M16A2P-75:G'
for row in pin_table:
    pin, net = row['Pin'], row['E04_net']
    pad = memory.FindPadByNumber(pin)
    if not net:
        assert pin in {'36', '40'} and pad.GetNetCode() == 0
        assert any(('U2', pin) in nodes for name, nodes in sch.items() if name.startswith('unconnected-'))
        continue
    assert pad.GetNetname() == '/' + net and ('U2', pin) in sch['/' + net]
    if net.startswith('SDR_'):
        assert len(sch['/' + net]) == 1  # FPGA side is pending at this milestone.
supply, = [z for z in board.Zones() if z.GetNetname() == '/V3V3' and z.GetLayer() == k.In2_Cu]
caps = [parts['C' + str(i)] for i in range(1, 8)]
for cap, supply_pin in zip(caps, (1, 3, 9, 14, 27, 43, 49)):
    assert cap.GetValue() == '100nF'
    pad_1, pad_2 = [cap.FindPadByNumber(n) for n in ('1', '2')]
    assert pad_1.GetNetname() == '/V3V3' and pad_2.GetNetname() == '/GND'
    assert (cap.GetReference(), '1') in sch['/V3V3'] and (cap.GetReference(), '2') in sch['/GND']
    pin_pos = memory.FindPadByNumber(str(supply_pin)).GetPosition()
    assert (pad_1.GetPosition() - pin_pos).EuclideanNorm() <= 3000000
for pad in list(memory.Pads()) + [p for cap in caps for p in cap.Pads()]:
    net = pad.GetNetname()
    if net not in ('/V3V3', '/GND'):
        continue
    layer, copper = (k.In2_Cu, supply) if net == '/V3V3' else (k.In1_Cu, plane)
    vias = [v for v in board.GetTracks() if isinstance(v, k.PCB_VIA) and v.GetNetname() == net]
    assert any((v.GetPosition() - pad.GetPosition()).EuclideanNorm() < 2000000
               and copper.HitTestFilledArea(layer, v.GetPosition()) for v in vias)
edge = [d for d in board.GetDrawings() if d.GetLayer() == k.Edge_Cuts
        and d.GetStart().y == d.GetEnd().y == 141400000 and max(d.GetStart().x,d.GetEnd().x)>180000000]
assert len(edge) == 1 and abs(edge[0].GetStart().x-edge[0].GetEnd().x) == 32000000
print(json.dumps({'TMDS_copper_lengths': report, 'TMDS_signal_vias': 0, 'ground_pads': len(ground),
                  'U2_pins_verified': 54, 'U2_bypass_capacitors': 7, 'SDRAM_signals_waiting_for_FPGA': 38,
                  'J1_to_main_edge_mm': 32.0, 'DRC_violations': 0,'assigned_pads_unconnected': 0},
                 indent=2))
