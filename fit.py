from beatnik import *
# Test nominal fits and removal, not just the closed pose.
for shell in [body,coat]:assert (shell^b(0,-29,13,8,7,4)).volume()<.001
assert len(parts)==17, 'expected light shield and both hood cords'
def item(key):return next(m for name,(m,*_) in parts.items() if name.startswith(key))
for x,z in [(-10,8),(10,33)]:
 assert (item('10')^b(x,-28.5,z,2,.8,2)).volume()>3
 assert (body^b(x,-28.5,z,2,.8,2)).volume()<.001
assert (item('11')^c(0,0,-1,16.55,5)).volume()<.001
for j in ['12_snurka_L','12_snurka_P','11']:
 d='04' if j=='11' else '10'
 step=-.03 if j=='11' else .03
 contact=(item(j).translate((0,0,step))^item(d)).volume()/.03
 print(j,'bond mm2',round(contact,1));assert contact>12
for step in [0.2,1,4,10,20,30]:
 for name,(m,*_) in parts.items():
  if name.startswith('02'):continue
  assert (lid.translate((0,0,step))^m).volume()<.001,name
  if name.startswith(('01','03','04','05','06','07','11')):
   assert (m.translate((0,step,0))^coat).volume()<.001,name
print('Lid and head extraction samples OK')
