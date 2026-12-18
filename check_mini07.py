from mini07 import model,head,hoodie,hardware,mesh,c,Y,gauge,board,keeper,lcd,b
from mini06 import head as original
from itertools import combinations
for k,(m,col,rot) in model.items():
 t=mesh(m.rotate(rot));print(k,t.extents.round(2),t.is_volume,t.body_count,flush=True)
 assert t.is_volume and t.body_count==1 and min(t.extents)>1
for (k,(m,*_)),(l,(q,*_)) in combinations(model.items(),2):
 assert (m^q).volume()<.001,(k,l,(m^q).volume())
for j,(key,obj) in enumerate(hardware.items()):
 for name,(m,*_) in model.items():
  assert (m^obj).volume()<.001,(key,name,(m^obj).volume())
 for k in list(hardware)[:j]:assert (obj^hardware[k]).volume()<.001,(k,key)
for dz in (0,.5,2,5,10,15,20,25,30,40,50):
 for i in (-1,1):
  assert (head^c(i*22.2,Y,8.2+dz,2.1,2)).volume()<.001
 assert (head^hardware['LCD'].translate((0,0,dz))).volume()<.001
 for k in ('02','03','04'):
  a=model[k][0].translate((0,0,dz));assert (a^head).volume()<.001,(k,dz,(a^head).volume())
 for k,(m,*_) in model.items():
  if k!='05':assert (m.translate((0,dz,0))^hoodie).volume()<.001,(k,dz)
for name,obj in hardware.items():
 if name.startswith('ESP'):
  for dz in (0,5,10,20,25,35,45):assert (obj.translate((0,0,dz))^head).volume()<.001
print('Five printable solids. No overlap with tested electronics; sampled assembly paths clear.')# Tab was wider than the depth available below the old window.
assert (original^board.translate((0,-Y,0))).volume()>80
assert (head^c(0,Y,-4,16.2,6.4)).volume()<.001
assert (keeper.translate((0,0,-.5))^board).volume()>5
for dx in (-.3,0,.3):
 for dy in (-.3,0,.3):
  for dz in (0,1.5,4,8,15,28,40):
   assert (head^lcd.translate((dx,dy,dz))).volume()<.001,(dx,dy,dz)
for i in [-1,1]:
 assert (head^c(i*22.2,Y,8.2,2.1,40)).volume()<.001
assert mesh(gauge).is_volume and mesh(gauge).body_count==1
print('Rectangular tab, header, edge retention, optical opening and gauge OK.')
