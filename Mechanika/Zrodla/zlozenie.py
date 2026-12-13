from geometry import *
import cadquery as cq
from cadquery import exporters
import ezdxf
wp=cq.Workplane
def box(x0,x1,y0,y1,z0,z1):
 return wp('XY').box(x1-x0,y1-y0,z1-z0).translate(((x1+x0)/2,(y1+y0)/2,(z1+z0)/2))
def drill(x,y,diam): return wp('XY').workplane(offset=-4).center(x,y).circle(diam/2).extrude(6)
def stamps(dr,dxf,layer): 
 for d,h in dr:dxf.add_circle((-d,h),diameters[layer]/2,dxfattribs={'layer':layer})
anchors=[(3.7,56-7.85),(3.7,56+7.85),(8.6,56-7.25),(8.6,56+7.25)]
board=wp('XY').polyline([(-d,h) for d,h in outline]).close().extrude(-1.6)
for dr,di in [(holes,3.5),(anchors,1.3)]:
 for d,h in dr: board=board.cut(drill(-d,h,di))
panelpart=wp('YZ').polyline(panel).close().extrude(-thick)
wh,wz,ww,wt=window
punch=box(-1.2,.3,wh-ww/2,wh+ww/2,wz-wt/2,wz+wt/2).edges('|X').fillet(.55)
br=panelpart.cut(punch)
# Chassis ear folds outward. Dimensions across the chassis and open slot are provisional.
ear=box(-.8,11.0,100.57,101.37,-4.4,14)
slot=cq.Solid.makeCylinder(2.4,2,cq.Vector(6.6,100.0,6.6),cq.Vector(0,1,0))
ear=ear.cut(slot).cut(box(6.6,12,100,102,4.2,9))
br=br.union(ear)
for d,h in holes:
 tab=box(-13.1,-.2,h-4,h+4,-2.4,-1.6).cut(drill(-d,h,3.4))
 br=br.union(tab)
# Turned opening in the simplified HDMI shield allows the mouth and orientation to read in STEP.
shell=box(-9.1,-.1,48.5,63.5,0,6.1)
cavity=wp('YZ',origin=(-.05,0,0)).polyline([(49.25,4.9),(62.75,4.9),(62.75,2),(61.55,1.05),(50.45,1.05),(49.25,2)]).close().extrude(-6.3)
shell=shell.cut(cavity)
model=cq.Assembly(name='RetroZen_A4000D_HDMI_M02')
items=[]
def add(obj,name,rgb):
 model.add(obj,name=name,color=cq.Color(*rgb));items.append((obj,name,rgb))
add(board,'PCB_1p6_MECH',(.11,.35,.30));add(br,'BRACKET_FIT_GAUGE',(.64,.70,.74));add(shell,'J3_HDMI_envelope',(.66,.62,.56))
for ref,(d,h,dx,dh,z) in parts.items():add(box(-d-dx/2,-d+dx/2,h-dh/2,h+dh/2,0,z),ref+'_envelope',(.16,.18,.19))
for d,n in fingers:
 for side,z0 in [('F',0),('B',-1.62)]:
  pads=[box(-d-i*2.54-.8,-d-i*2.54+.8,.5,7.5,z0,z0+.02).val() for i in range(n)]
  add(cq.Compound.makeCompound(pads),'Video_'+str(n*2)+'_'+side,(.79,.61,.25))
model.export(str(mech/'RetroZen_A4000D_HDMI_M02.step'))
for obj,name in [(board,'PCB_szablon'),(br,'Sledz_przymiarka')]:
 exporters.export(obj,str(mech/(name+'_M02.stl')),tolerance=.025,angularTolerance=.15)
diameters={'H_M3':3.5,'HDMI_ANCHORS':1.3}
doc=ezdxf.new('R2010');doc.units=4;ms=doc.modelspace()
for l in ['PCB','H_M3','HDMI_ANCHORS','CONTACTS_TOP']:doc.layers.new(l)
ms.add_lwpolyline([(-d,h) for d,h in outline],close=True,dxfattribs={'layer':'PCB'})
stamps(holes,ms,'H_M3');stamps(anchors,ms,'HDMI_ANCHORS')
for d,n in fingers:
 for i in range(n):
  x=-d-i*2.54;ms.add_lwpolyline([(x-.8,.5),(x+.8,.5),(x+.8,7.5),(x-.8,7.5)],close=True,dxfattribs={'layer':'CONTACTS_TOP'})
doc.saveas(mech/'PCB_obrys_i_osie_M02.dxf')
# Explicit checks against solid geometry, including the two joined bracket tabs.
def volume(a,b):
 z=a.intersect(b);return sum(s.Volume() for s in z.solids().vals())
checks={'pcb_bracket_overlap_mm3':volume(board,br),'hdmi_bracket_overlap_mm3':volume(shell,br),
        'shell_board_overlap_mm3':volume(shell,board),'axial_nose_panel_clearance_mm':round(1.1-thick,3),'main_edge_to_inner_panel_mm':round(main_rear_d-thick,3),
        'aperture_to_shell_clearance_per_side_h_mm':(ww-15)/2,'aperture_to_shell_clearance_per_side_z_mm':(wt-6.1)/2,
        'bracket_single_solid':len(br.solids().vals())==1,'pcb_single_solid':len(board.solids().vals())==1,
        'pcb_valid':bool(board.val().isValid()),'bracket_valid':bool(br.val().isValid())}
for a in ['pcb_bracket_overlap_mm3','hdmi_bracket_overlap_mm3','shell_board_overlap_mm3']:assert checks[a]<1e-6
assert all(checks[a] for a in ('bracket_single_solid','pcb_single_solid','pcb_valid','bracket_valid'))
(out/'Dokumentacja'/'CAD_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
