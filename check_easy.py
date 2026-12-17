from easy import *
from itertools import combinations
for variant in 'AB':
 group=assembly(variant)
 assert len(group)==5
 for k,(m,_,rot) in group.items():
  t=mesh(m.rotate(rot)); assert t.body_count==1 and t.is_volume,(k,t.body_count)
  assert all(t.extents<220)
  solid=m.rotate(rot)
  area=(solid^b(0,0,t.bounds[0,2],300,300,.4)).volume()/.2
  assert area>400,(k,area)
 for (a,(u,*_)),(d,(v,*_)) in combinations(group.items(),2):
  assert (u^v).volume()<.001,(a,d,(u^v).volume())
 lcd=c(0,0,2.4,LCD/2,6) if variant=='A' else b(0,0,5.4,36,44.5,6)
 for key,(m,*_) in group.items():
  for obj in [lcd,b(0,-10,40-L/2,W,6,L),b(0,USB_Y,43,14,7,8),b(0,-42,22,31,24,13),b(0,-29,13,8,7,4)]:
   assert (obj^m).volume()<.001,key
 for dz in [0,.5,2,6,12,24,36,48]:
  assert (phones.translate((0,0,dz))^group['01'+variant+'_head'][0]).volume()<.001
  for k,(m,*_) in group.items():
   if not k.startswith('02'):assert (lid.translate((0,0,dz))^m).volume()<.001,k
   if not k.startswith('05'):assert (m.translate((0,dz,0))^torso).volume()<.001,k
 print(variant,'5 solids; electronics, lid and fitting paths OK')
