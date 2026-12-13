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
file = root / 'KiCad' / 'RetroZen_A4000D_HDMI_E05.kicad_pcb'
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
assert ground == {pin for pin in sch['/GND'] if not pin[0].startswith('#')}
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
        assert len(sch['/' + net]) == 2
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
# Check all named schematic nets against all copper pads, including the slot input and filtered rails.
board_nets = {}
for ref, footprint in parts.items():
    for pad in footprint.Pads():
        if pad.GetNetCode() and pad.GetNumber():
            board_nets.setdefault(pad.GetNetname(), set()).add((ref, pad.GetNumber()))
physical_sch = {name: {(ref, n) for ref, n in ends if not ref.startswith('#')}
                for name, ends in sch.items() if name.startswith('/')}
assert board_nets == physical_sch, {n for n in board_nets.keys() | physical_sch.keys()
                                   if board_nets.get(n) != physical_sch.get(n)}

with (root / 'Elektronika' / 'SDRAM_MAX10_E05.csv').open() as mapping_file:
    mapping = list(csv.DictReader(mapping_file))
qsf = (root / 'FPGA' / 'sdram_e05.qsf').read_text()
assert len(mapping) == len({row['U1_pad'] for row in mapping}) == 38
assert {row['SDRAM_net'] for row in mapping} == {row['E04_net'] for row in pin_table if row['E04_net'].startswith('SDR_')}
bus = {}
for row in mapping:
    net = '/' + row['SDRAM_net']
    fp_pad, ram_pad = ('U1', row['U1_pad']), ('U2', row['U2_pad'])
    port = '{' + row['FPGA_port'] + '}'
    assert f"set_location_assignment PIN_{row['U1_pad']} -to {port}" in qsf.splitlines()
    assert f'set_instance_assignment -name IO_STANDARD "3.3-V LVTTL" -to {port}' in qsf.splitlines()
    names = [net]
    if net == '/SDR_CLK':
        assert fp_pad == ('U1','33') and ram_pad == ('U2','38') and parts['R1'].GetValue() == '22R'
        assert board_nets[net] == {('R1','2'), ram_pad}
        assert board_nets['/SDR_CLK_SRC'] == {fp_pad, ('R1','1')}
        names.append('/SDR_CLK_SRC')
    else:
        assert board_nets[net] == {fp_pad, ram_pad}
    copper = [t for t in board.GetTracks() if t.GetNetname() in names]
    tracks = [t for t in copper if not isinstance(t, k.PCB_VIA)]
    assert tracks and all(t.GetLayer() in (k.F_Cu, k.B_Cu) for t in tracks)
    bus[net[1:]] = {'copper_mm': round(sum(t.GetLength() for t in tracks) / 1e6, 3),
                    'vias': len(copper) - len(tracks)}

u1 = parts['U1']
assert u1.GetValue() == '10M08SAE144C8G'
assert {int(p.GetNumber()) for p in u1.Pads() if p.GetNumber()} == set(range(1,146))
expected_rails = {
    '/V3V3': [1,9,23,31,36,37,40,49,51,67,72,73,82,94,103,108,109,115,117,128,139,144],
    '/FPGA_VCCA': [2,34,35,71,107,143],
    '/GND': [3,4,42,53,63,68,83,95,104,116,125,133,137,142,145],
}
for net, positions in expected_rails.items():
    for pin in positions:
        assert ('U1',str(pin)) in board_nets[net]
assert u1.FindPadByNumber('5').GetNetCode() == 0  # ADC reference unused.
for ref, name in [('TP1','/SLOT_5V'),('TP2','/V3V3'),('TP3','/GND'),('TP4','/FPGA_VCCA')]:
    assert (ref,'1') in board_nets[name]
assert {n for ref,n in board_nets['/SLOT_5V'] if ref in ('J1','J2')} == {'6','8','35'}
for n, net in [('1','/SLOT_5V'),('2','/GND'),('3','/V3V3')]:
    assert ('U4',n) in board_nets[net]
for bead, name in enumerate(('FPGA_VCCA','HDMI_DVDD','HDMI_TVDD','HDMI_PVDD'), 1):
    assert (f'FB{bead}','1') in board_nets['/V3V3'] and (f'FB{bead}','2') in board_nets['/'+name]

edge = [d for d in board.GetDrawings() if d.GetLayer() == k.Edge_Cuts
        and d.GetStart().y == d.GetEnd().y == 141400000 and max(d.GetStart().x,d.GetEnd().x)>180000000]
assert len(edge) == 1 and abs(edge[0].GetStart().x-edge[0].GetEnd().x) == 32000000
print(json.dumps({'TMDS_copper_lengths': report, 'TMDS_signal_vias': 0, 'ground_pads': len(ground),
                  'U2_pins_verified': 54, 'U2_bypass_capacitors': 7, 'SDRAM_routed': bus, 'U1_supply_pins': 28,
                  'physical_named_nets': len(board_nets),
                  'J1_to_main_edge_mm': 32.0, 'DRC_violations': 0,'assigned_pads_unconnected': 0},
                 indent=2))
