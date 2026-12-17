from manifold3d import Manifold as M
import numpy as np, trimesh as tm
from pathlib import Path
from itertools import combinations
P=Path(__file__).parent
# mm. X right, Y up, Z from face towards back
LCD=39.5 # round PCB envelope
WINDOW=33.2
W,L=18.0,23.0 # SuperMini width and length
USB_Y=-10.4
N=144
def b(x,y,z,a,d,h):return M.cube((a,d,h),True).translate((x,y,z))
def c(x,y,z,r,h):return M.cylinder(h,r,quality=N).translate((x,y,z))
def rr(w,h,r,z,t):return M.batch_hull([c(i*(w/2-r),j*(h/2-r),z,r,t) for i in [-1,1] for j in [-1,1]])
def ball(a,d,h):return M.sphere(1,92).scale((a,d,h))
parts={}
def add(k,m,col,rot=(0,0,0)):parts[k]=(m,col,rot)
red='#e43a29';ink='#242632';gold='#343644';milk='#fff0d4'
hood='#bd211c';glass='#0c1018'
# Rounded helmet, flattened ear pads and seat
cut=b(0,7,20,62,72,60)
outer=M.batch_hull([c(0,0,0,30.5,.4),c(0,0,2.4,32.9,1),c(0,0,6,34.4,1),c(0,0,12,35,17),c(0,0,34,34.4,1),c(0,0,39,33.5,1)])^cut
inner=c(0,0,2.4,31,40)^b(0,6,20,57,65,60)
wire=b(0,-29,13,9,10,5)
# Separate black sleeve keeps the pale shell out of the optical path.
BORE=WINDOW/2+1.3
body=outer-inner-c(0,0,-1,BORE,5)-wire
pins=[(-10,8),(10,33)]
def up(x,y,z,r,h):return c(0,0,0,r,h).rotate((-90,0,0)).translate((x,y,z))
for x,z in pins:body-=up(x,-29.3,z,2.4,2.0)
lid=(c(0,0,40,33.5,2.6)^cut)
for i in [-1,1]:
 for j in [-1,1]:
  x,y=i*25,j*10
  body=(body+c(x,y,2,3.8,38))-c(x,y,30,0.85,12)
  lid-=c(x,y,39,1.2,5)
 # Rounded waveform vents, away from screws and board shelf.
 for x,h in [(2.25,9),(6.75,16),(11.25,11),(15.75,6)]:
  lid-=rr(2.4,h,1.2,39,5).translate((i*x,13,0))
# shelf, 0.6 mm foam, PCB underside at -13
shelf=b(0,-14.7,40-L/2,W+4,2.2,L+.4)
for i in [-1,1]:shelf+=b(i*(W/2+1.1),-13.6,40-L/2,1.5,3.8,L+.4)
lid=(lid+shelf)-b(0,USB_Y,42,15,8,7)
# Recess the USB surround by 0.9 mm for a short plug shoulder.
lid-=rr(19,11,2,41.7,2).translate((0,USB_Y,0))
def guide(square):
 if square:return (b(0,0,4.3,40,48.5,4.2)-b(0,0,4,36.8,45.3,6))-b(0,-23,4,29,6,8)
 r=LCD/2+.4
 return (c(0,0,2.2,r+1.6,4.2)-c(0,0,2,r,5))-b(0,-20,5,28,18,8)
add('01A_helma_kruh',body+guide(False),milk)
add('02_zada',lid,ink,(180,0,0))
# ivory lip, dark glass surround
def profile(stations):
 return M.batch_hull([c(0,0,z,r,.1) for z,r in stations])
# Low dome printed broad base down; the center of the visor stays open.
bead=profile([(-2.9,28.1),(-2.6,28.8),(-1.9,29.55),(-1,30),(-.1,30.1)])-c(0,0,-3,27.65,4)
add('03_lem',bead,milk,(180,0,0))
visor=profile([(-5.6,17.4),(-5.45,19.5),(-5.1,21.5),(-4.48,23.5),(-3.55,25),(-2.5,26.2),(-1.35,27),(-.1,27.4)])-c(0,0,-6,WINDOW/2,7)
add('04_maska',visor,glass,(180,0,0))
band=(profile([(15,37.6),(16.4,39),(24.5,39),(25.9,37.6)])-c(0,0,14,35,13))^b(0,37,20,90,40,30)
band-=c(0,0,19.8,40,1.4)-c(0,0,19.7,38.2,1.8)
add('05_most',band,ink)
# seated sweatshirt with a removable head, cable route and accessory bay
H=M.batch_hull
def e(x,y,z,a,d,h):return ball(a,d,h).translate((x,y,z))
flat=b(0,-48.5,22,90,39,60)
# Seated body, oversized hood folded in two layers and a kangaroo pocket.
coat=H([e(0,-57,22,24,15,22),e(0,-40,21,21,13,17)])
coat+=e(0,-34,22,29,9,24)
coat+=e(0,-38,22,26,6,22)
coat+=H([e(0,-55,2,15,5,4),e(0,-48,3,10,3.8,4)])
for i in [-1,1]:
 coat+=H([e(i*22,-42,20,8.5,10,11),e(i*23,-54,9,9,8,10)])
 coat+=e(i*21,-55,5,8,7.8,9)
 coat+=e(i*12,-59,9,12,12,15)
 # Compressed sleeve seam and inset hand opening.
 coat-=H([e(i*29,-51,3,1.1,1.1,1.1),e(i*23,-48,0,1.15,1.15,1.15)])
 # Neck fold running from shoulder to centre.
 coat+=H([e(i*16,-34,5,4,4,5),e(i*4,-38,1.5,4,3.6,3.9)])
# Two raised lobes of the hood flank the cheeks. Keep a vertical
# insertion path, 0.55 mm radial clearance and the lid accessible.
wrap=M()
for i in [-1,1]:
 wrap+=H([e(i*19,-34,11,11,8,13),e(i*26,-27,24,7.8,8.5,15)])
 wrap+=H([e(i*18,-35,7,10,7,10),e(i*26,-30,18,8.4,6,14)])
wrap-=c(0,0,-9,35.55,56)
coat=(coat^flat)+wrap
# Cross-over collar, turned cuffs and short raised drawstrings.
for i in [-1,1]:
 coat+=H([e(i*16,-34.5,3,4.2,4,5),e(i*3,-38.5,-.4,4.1,3.2,3.1)])
 # Flat mounting lands for contrasting curved drawstrings.
 land=H([e(i*5,-38,-1.7,2.5,2.5,2.8),e(i*6,-42.4+i*.6,-1,2.55,2.65,3)])
 coat+=land
 coat+=e(i*24,-52,5,7.4,5.2,8.3)
cords=[]
for i,side_name in [(-1,'L'),(1,'P')]:
 # Clip only the local bonding area so the surrounding collar stays rounded.
 cutout=b(i*6,-40,-6,7,11,7)
 coat-=cutout
 rope=H([e(i*5,-38,-2.5,1.35,1.35,1.55),e(i*6,-42.4+i*.6,-2.5,1.35,1.35,1.55)])
 rope+=e(i*6,-42.4+i*.6,-2.5,1.95,2.25,2.05)
 rope+=e(i*5,-38,-2.5,1.85,1.85,1.85)
 cords.append(('12_snurka_'+side_name,rope^cutout))
coat=coat-b(0,-41,22,32,28,14)-b(0,-34,14,9,14,7)
for i,s in [(-1,'L'),(1,'P')]:
 def side(m):return m.rotate((0,i*90,0)).translate((31*i,0,20.5))
 pad=profile([(0,14),(1.6,15.6),(3,16.2),(5,16),(5.9,15)])
 cup=pad+profile([(5.8,14),(7.7,15.8),(10,15.8),(12,14.4),(12.9,12)])
 # Integrated yoke, slight assembly clearance below headband
 yoke=rr(8,9,2,1.3,5.3).translate((0,12.3,0))
 add('06_musle_'+s,side(cup+yoke),ink,(0,-90*i,0))
 cap=profile([(13,11.3),(14,11.3),(14.6,10.45)])
 cap-=c(0,0,14.14,9.48,1)-c(0,0,14,8.48,1.5)
 for x,h in [(-5,4),(-2.5,9),(0,14),(2.5,7),(5,4)]:cap-=b(x,0,14.5,1.32,h,1.4)
 add('07_beat_'+s,side(cap),gold,(0,-90*i,0))
 # Rounded booties with a recessed tonal sole, no contrasting sneakers.
 shoe=e(i*12,-58,-1,11.3,12.7,16)^b(i*12,-51,-4,24,34,16)
 shoe=shoe^b(0,-50,0,60,44,24)
 coat-=b(i*12,-57,-6,23,26,20)
 add('08_teniska_'+s,shoe,red,(180,0,0))
 sole=profile([(-14.2,6.3),(-13.7,7.2),(-12.1,7.9)]).translate((i*12,-58,0))
 # Tonal paw: one metatarsal pad and three toes recessed into the sole
 sole-=rr(7.5,4.6,2.25,-15,1.7).translate((i*12,-60.1,0))
 for x in [-3.35,0,3.35]:sole-=c(i*12+x,-54.4 if not x else -55.55,-15,1.4,1.7)
 add('09_vzorek_'+s,sole,hood,(180,0,0))
# Keyed shoulder. Pins locate parts; they are not snap hooks.
for x,z in pins:
 peg=M.cylinder(.5,2.1,1.6,quality=N).rotate((-90,0,0)).translate((x,-28.25,z))
 coat+=up(x,-29.4,z,2.1,1.2)+peg
add('10_mikina',coat,red,(-90,0,0))
shield=c(0,0,0,BORE-.3,2.1)-c(0,0,-1,WINDOW/2,4)
add('11_clona',shield,glass)
for name,cord in cords:add(name,cord,milk,(180,0,0))
usb=lid^b(0,-11,32,W+6,16,32)
def coupon(sq):return ((b(0,0,1.2,40,48.5,2.4) if sq else c(0,0,0,LCD/2+2,2.4))-c(0,0,-1,BORE,5))+guide(sq)
def mesh(m):
 q=m.to_mesh();return tm.Trimesh(q.vert_properties[:,:3],q.tri_verts)
if __name__=='__main__':
 for (a,(u,*_)),(d,(v,*_)) in combinations(parts.items(),2):
  assert (u^v).volume()<.001,(a,d,(u^v).volume())
 for name,m in [('display',c(0,0,2.4,LCD/2,6)),('bay',b(0,-42,22,31,24,13)),('C3',b(0,-10,40-L/2,W,6,L)),('USB',b(0,USB_Y,43,14,7,8))]:
  for k,(p,*_) in parts.items():assert (p^m).volume()<.001,(k,name,(p^m).volume())
 square=body+guide(True)
 assert (square^b(0,0,5.4,36,44.5,6)).volume()<.001
 for k,(m,*_) in parts.items():
  if not k.startswith('01'):assert (m^square).volume()<.001,k
 parts['01B_helma_obdelnik']=(square,milk,(0,0,0))
 for k,(m,col,rot) in dict(parts,test_A=(coupon(False),red,(0,0,0)),test_B=(coupon(True),red,(0,0,0)),test_USB=(usb,ink,(180,0,0))).items():
  a=mesh(m.rotate(rot));a.apply_translation(-a.bounds[0]);f=P/(k+'.stl');a.export(f);t=tm.load(f);print(k,t.is_volume,t.body_count,t.extents.round(2));assert t.is_volume and t.body_count==1
 print('XYZ',tm.util.concatenate([mesh(v[0]) for v in parts.values()]).extents)