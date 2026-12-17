from mini06 import model, head, hoodie, hardware, mesh, c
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
  assert (head^c(i*22.35,0,10+dz,1.96,2)).volume()<.001
 assert (head^hardware['LCD'].translate((0,0,dz))).volume()<.001
 for k in ('02','03','04'):
  a=model[k][0].translate((0,0,dz));assert (a^head).volume()<.001,(k,dz,(a^head).volume())
 for k,(m,*_) in model.items():
  if k!='05':assert (m.translate((0,dz,0))^hoodie).volume()<.001,(k,dz)
for name,obj in hardware.items():
 if name.startswith('ESP'):
  for dz in (0,5,10,20,25,35,45):assert (obj.translate((0,0,dz))^head).volume()<.001
print('Five printable solids. No overlap with tested electronics; sampled assembly paths clear.')
