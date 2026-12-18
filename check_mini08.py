from mini08 import model,head,hoodie,back,hardware,mesh,c,Y,keeper,board,lcd,b,arms,guide,heart,patch
from mini07 import head as h7
from itertools import combinations
for k,(m,col,rot) in model.items():
 t=mesh(m.rotate(rot));print(k,t.extents.round(2),t.is_volume,t.body_count,flush=True)
 assert t.is_volume and t.body_count==1 and min(t.extents)>1
for (k,(m,*_)),(l,(q,*_)) in combinations(model.items(),2):
 assert (m^q).volume()<.001,(k,l,(m^q).volume())
for key,obj in hardware.items():
 for name,(m,*_) in model.items():assert (m^obj).volume()<.001,(key,name,(m^obj).volume())
# Preserve the tested seat and all front-side guide surfaces.
seat=b(0,Y,3,41,49,10)
assert ((h7-head)^seat).volume()<.001 and ((head-h7)^seat).volume()<.001
assert (head^c(0,Y,-4,16.2,6.4)).volume()<.001
assert (keeper.translate((0,0,-.5))^board).volume()>5
for dx in (-.3,0,.3):
 for dy in (-.3,0,.3):
  for dz in (0,2,10,20,40):assert (head^lcd.translate((dx,dy,dz))).volume()<.001
for dz in (0,.5,2,5,10,15,20,25,30,40,50):
 for k in ('03','04'):
  assert (model[k][0].translate((0,0,dz))^head).volume()<.001
 for k,(m,*_) in model.items():
  if k!='05':assert (m.translate((0,dz,0))^hoodie).volume()<.001,(k,dz)
 for m in [guide]+[g for k,g in hardware.items() if k.startswith('ESP')]:
  assert (m.translate((0,0,dz))^head).volume()<.001
# Undeformed hooks must catch, but must also clear the shell when pressed inward.
for s,arm in arms.items():
 assert (arm.translate((0,0,2))^head).volume()>1
 pressed=arm.translate((-s*1.35,0,0))
 for dz in range(0,27):assert (pressed.translate((0,0,dz))^head).volume()<.001,(s,dz)
 for k,obj in hardware.items():assert (pressed^obj).volume()<.001,k
# Check that the heart is a recess, with continuous material underneath.
assert (heart^hoodie).volume()<.001
assert (b(0,-35.8,-.4,8,6,1.3)-hoodie).volume()<.001
print('LCD seat, insertion samples, hook catch/release envelopes and heart backing OK')
# Full insertion path from above. No spring stop to depress or hook to pass.
for dy in [0,.25,.5,1,2,4,8,12,16,20,24,30]:
 for name,m in hardware.items():
  if name.startswith('ESP') and name!='ESP USB':
   assert (back^m.translate((0,dy,0))).volume()<.001,(name,dy)
assert (b(0,3.55,28,9,5.3,23)-back).volume()<.001
assert (b(0,3.55,15,22,5,2.4)-back).volume()<.001
print('Rigid C3 support, crosspiece and drop-in path OK')
from mini08 import wall, lever
# A square shoulder, not the ramp, has to bear the unplugging load.
for s,arm in arms.items():
 assert (arm.translate((0,0,.29))^head).volume()<.001
 assert (b(s*24.4,-5,20.94,.78,6,.1)-arm).volume()<.001
 hit=(arm.translate((0,0,.35))^head).bounding_box()
 assert hit[3]-hit[0]>=.79
assert (keeper.translate((0,0,.05))^guide).volume()>.1
for y in (-15.7,5.7):
 zone=b(25,y,18.3,6,14,6)
 assert (wall^zone).volume()>=.8*(head^zone).volume()
assert (wall^lever).volume()<.001 and (wall^lever.translate((0,0,.35))).volume()>.1
for dz in range(27):assert (wall^lever.translate((-1.35,0,dz))).volume()<.001
print('Shoulders, keeper endplay and ribbed coupon OK')
