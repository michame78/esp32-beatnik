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
N=96
def b(x,y,z,a,d,h):return M.cube((a,d,h),True).translate((x,y,z))
def c(x,y,z,r,h):return M.cylinder(h,r,quality=N).translate((x,y,z))
def rr(w,h,r,z,t):return M.batch_hull([c(i*(w/2-r),j*(h/2-r),z,r,t) for i in [-1,1] for j in [-1,1]])
def ball(a,d,h):return M.sphere(1,48).scale((a,d,h))
parts={}
def add(k,m,col,rot=(0,0,0)):parts[k]=(m,col,rot)
red='#eb4936';ink='#25293c';gold='#ffa629';milk='#ffedcd'
# Rounded helmet, flattened ear pads and seat
cut=b(0,5,20,62,68,60)
outer=M.batch_hull([c(0,0,0,30.5,1),c(0,0,3,33.5,37)])^cut
inner=c(0,0,2.4,31,40)^b(0,6,20,57,65,60)
wire=b(0,-29,13,9,10,5)
body=outer-inner-c(0,0,-1,WINDOW/2,5)-wire
lid=(c(0,0,40,33.5,2.6)^cut)
for i in [-1,1]:
 for j in [-1,1]:
  x,y=i*25,j*10
  body=(body+c(x,y,2,3.8,38))-c(x,y,30,0.85,12)
  lid-=c(x,y,39,1.2,5)
 for y in [10,14,18]:lid-=rr(11,2,1,39,5).translate((i*10,y,0))
# shelf, 0.6 mm foam, PCB underside at -13
shelf=b(0,-14.7,40-L/2,W+4,2.2,L+.4)
for i in [-1,1]:shelf+=b(i*(W/2+1.1),-13.6,40-L/2,1.5,3.8,L+.4)
lid=(lid+shelf)-b(0,USB_Y,42,15,8,7)
def guide(square):
 if square:return (b(0,0,4.3,40,48.5,4.2)-b(0,0,4,36.8,45.3,6))-b(0,-23,4,29,6,8)
 r=LCD/2+.4
 return (c(0,0,2.2,r+1.6,4.2)-c(0,0,2,r,5))-b(0,-20,5,28,18,8)
add('01A_helma_kruh',body+guide(False),red)
add('02_zada',lid,ink,(180,0,0))
# ivory lip, dark glass surround
add('03_lem',c(0,0,-1.8,25.8,1.8)-c(0,0,-2,23.2,3),milk)
add('04_maska',M.batch_hull([c(0,0,-3,21.5,1),c(0,0,-1.4,22.95,1.4)])-c(0,0,-4,WINDOW/2,5),ink,(180,0,0))
band=(c(0,0,15,37,11)-c(0,0,14,33.5,13))^b(0,34,20,90,40,30)
add('05_most',band,ink)
# seated sweatshirt with a removable head, cable route and accessory bay
H=M.batch_hull
def e(x,y,z,a,d,h):return ball(a,d,h).translate((x,y,z))
flat=b(0,-46.5,22,90,35,60)
coat=H([e(0,-53,21,24,14,20),e(0,-38,22,20,12,17)])
coat+=e(0,-33,21,25,7.5,20)
coat+=e(0,-48,5,14,8,5)
for i in [-1,1]:
 coat+=H([e(i*20,-41,19,7,9,10),e(i*21,-51,12,8,8,10)])
 coat+=e(i*20,-53,8,7.5,7,8)
 coat+=e(i*12,-56,9,11.8,10,15)
 # drawcords
 coat+=H([e(i*5,-34,2,1.35,1.35,1.35),e(i*7,-44,3,1.35,1.35,1.35)])
 coat+=e(i*7,-44,3,1.95,2.5,1.95)
coat=(coat^flat)-b(0,-41,22,32,28,14)-b(0,-34,14,9,14,7)
for i,s in [(-1,'L'),(1,'P')]:
 def side(m):return m.rotate((0,i*90,0)).translate((31*i,0,20.5))
 cup=H([c(0,0,0,11.6,1),c(0,0,3,14,5),c(0,0,8,12,2)])
 add('06_musle_'+s,side(cup),ink,(0,-90*i,0))
 cap=c(0,0,10,9.6,1.8)
 for x,h in [(-5,5),(-2.5,10),(0,14),(2.5,8),(5,4)]:cap-=b(x,0,11.6,1.35,h,1.5)
 add('07_beat_'+s,side(cap),gold,(0,-90*i,0))
 shoe=(e(i*12,-55,0,10.8,12,13)^b(i*12,-49,-4,24,30,16))
 shoe=shoe^b(0,-50,0,60,40,18)
 coat-=b(i*12,-55,-6,22,24,20)
 add('08_teniska_'+s,shoe,ink,(180,0,0))
 sole=rr(15,15,7,-11,2).translate((i*12,-55,0))
 for yy in [-59,-55,-51]:sole-=b(i*12,yy,-11,9,1.4,1.6)
 add('09_vzorek_'+s,sole,milk,(180,0,0))
add('10_mikina',coat,red,(-90,0,0))
usb=lid^b(0,-11,32,W+6,16,32)
def coupon(sq):return ((b(0,0,1.2,40,48.5,2.4) if sq else c(0,0,0,LCD/2+2,2.4))-c(0,0,-1,WINDOW/2,5))+guide(sq)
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
 parts['01B_helma_obdelnik']=(square,red,(0,0,0))
 for k,(m,col,rot) in dict(parts,test_A=(coupon(False),red,(0,0,0)),test_B=(coupon(True),red,(0,0,0)),test_USB=(usb,ink,(180,0,0))).items():
  a=mesh(m.rotate(rot));a.apply_translation(-a.bounds[0]);f=P/(k+'.stl');a.export(f);t=tm.load(f);print(k,t.is_volume,t.body_count,t.extents.round(2));assert t.is_volume and t.body_count==1
 print('XYZ',tm.util.concatenate([mesh(v[0]) for v in parts.values()]).extents)