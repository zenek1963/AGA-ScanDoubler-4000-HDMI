from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
import json
import re
from zipfile import ZipFile, ZIP_DEFLATED
import pcbnew

import sys

root = Path(__file__).resolve().parents[2]
plots = Path(sys.argv[1]).resolve()
b = pcbnew.LoadBoard(str(root / 'KiCad/RetroZen_A4000D_HDMI_E06.kicad_pcb'))
job = json.loads(next(plots.glob('*.gbrjob')).read_text())
assert job['GeneralSpecs']['LayerNumber'] == b.GetCopperLayerCount() == 4
files = job['FilesAttributes']
assert len(files) == len(set(a['Path'] for a in files)) == len(list(plots.glob('*.gbr'))) == 11
for row in files:
    body = (plots / row['Path']).read_text()
    assert ('%TF.FileFunction,' + row['FileFunction'].replace('SolderPaste','Paste')).lower() in body.lower() and '%MOMM*%' in body
    assert body.rstrip().endswith('M02*') and re.search(r'D0[13]\*',body)
edge = next(plots.glob('*Edge_Cuts.gbr')).read_text()
pairs = re.findall(r'X(-?\d+)Y(-?\d+)D02\*\s*X(-?\d+)Y(-?\d+)D01\*', edge)
neighbors = defaultdict(set)
for x,y,a,c in pairs:
    first, second = (x,y),(a,c)
    neighbors[first].add(second)
    neighbors[second].add(first)
assert neighbors and all(len(n)==2 for n in neighbors.values())
start = next(iter(neighbors))
seen=set()
todo=[start]
while todo:
    pt = todo.pop()
    if pt not in seen:
        seen.add(pt)
        todo.extend(neighbors[pt]-seen)
assert len(seen)==len(neighbors)
def to_mm(val):
    return Decimal(val)/1000000
holes = {'NPTH':Counter(), 'PTH':Counter()}
def add_hole(group, obj, drill):
    pos = obj.GetPosition()
    holes[group][to_mm(pos.x),-to_mm(pos.y),to_mm(drill)] += 1
for track in b.GetTracks():
    if isinstance(track, pcbnew.PCB_VIA):
        add_hole('PTH', track, track.GetDrillValue())
for footprint in b.GetFootprints():
    for pad in footprint.Pads():
        drill=pad.GetDrillSize()
        if drill.x:
            assert drill.x==drill.y
            add_hole('NPTH' if pad.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH else 'PTH', pad, drill.x)
for group, expected in holes.items():
    data=next(plots.glob('*-'+group+'.drl')).read_text()
    assert data.startswith('M48') and data.rstrip().endswith('M30') and 'METRIC' in data
    table = {tool:Decimal(d) for tool,d in re.findall(r'^T(\d+)C([.\d]+)$',data,re.M)}
    actual=Counter()
    for line in data.splitlines():
        if m:=re.fullmatch(r'T(\d+)',line):
            size=table[m[1]]
        if m:=re.fullmatch(r'X(-?[.\d]+)Y(-?[.\d]+)',line):
            actual[Decimal(m[1]),Decimal(m[2]),size]+=1
    missing = list(expected.elements())
    tolerance = Decimal("0.0005")
    for x, y, dia in actual.elements():
        matches = [point for point in missing if point[2] == dia and abs(point[0]-x) <= tolerance and abs(point[1]-y) <= tolerance]
        assert len(matches) == 1, (group, x, y, dia, matches)
        missing.remove(matches[0])
    assert not missing, (group, len(missing))
    print(group,sum(actual.values()))
erc = json.loads((root/'Verification/E06/ERC.json').read_text())
assert sum(len(s['violations']) for s in erc['sheets'])==0
drc = json.loads((root/'Verification/E06/DRC.json').read_text())
assert not drc['violations'] and not drc['unconnected_items']
name = 'RetroZen_A4000D_HDMI_E06_Gerber_Drill_REVIEW_ONLY.zip'
dest = root / 'Fabrication/E06' / name
with ZipFile(dest, 'w', compression=ZIP_DEFLATED, compresslevel=9) as archive:
    for f in sorted(plots.iterdir()):
        archive.write(f, f.name)
with ZipFile(dest) as archive:
    assert archive.testzip() is None and len(archive.namelist()) == 14
print("PASS: 11 Gerbers, job, separate PTH/NPTH drills, single closed board outline, drill coordinates and diameters, ZIP CRC.")
