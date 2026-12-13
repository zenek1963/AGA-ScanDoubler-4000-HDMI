from pathlib import Path
import cadquery as c
mechanics = Path(__file__).resolve().parents[1]
# Drawing Altera 04R-00476, nominal millimetres. Origin at package centre on PCB top.
a=c.Assembly(name='10M08SAE144')
outline=[(-10,-10),(10,-10),(10,10),(-9.25,10),(-10,9.25)]
body=c.Workplane('XY').workplane(offset=.1).polyline(outline).close().extrude(1.40)
mark=c.Workplane('XY').workplane(offset=1.44).center(-8.6,8.6).circle(.40).extrude(.08)
a.add(body.cut(mark),name='Epoxy',color=c.Color(.17,.18,.19))
a.add(c.Workplane('XY').box(5,5,.10).translate((0,0,.05)),name='GND_EP',color=c.Color(.70,.71,.72))
# Gull-wing lead cross section on XZ; 36 leads per side at 0.5 mm pitch.
leg=c.Workplane('XZ').polyline([(-9.94,.83),(-10.31,.83),(-10.53,.28),(-10.98,.20),(-10.98,.03),(-10.42,.09),(-10.20,.64),(-9.94,.64)]).close().extrude(.22).val()
pins=[]
for rot in (0,90,180,270):
 for i in range(36):pins.append(leg.translate((0,8.86-i*.5,0)).rotate((0,0,0),(0,0,1),rot))
a.add(c.Compound.makeCompound(pins),name='144_leads',color=c.Color(.73,.74,.75))
a.export(str(mechanics/'MAX10_E144.step'))
