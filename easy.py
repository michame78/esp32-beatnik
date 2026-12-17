"""Easy Print: five contiguous solids per build, coordinates in mm."""
from beatnik import *
OUT=P/'EasyPrint'
# Turn the mask over: broad flat front, 45 degree flare, integral locating lip.
mask=profile([(-4.1,25.6),(-1.1,28.6),(-.1,28.9)])
mask+=c(0,0,-.3,BORE-.3,2.4)
mask-=c(0,0,-6,WINDOW/2,10)
# Recess, not a separate trim ring.
mask-=c(0,0,-5,24.3,1.55)-c(0,0,-5.1,23.1,2)
# Rear sliding headband. Same flat print plane z=32 for arc and both cups.
phones=(c(0,0,14,39.6,18)-c(0,0,13,35.45,21))^b(0,37,22,90,40,30)
phones-=c(0,0,21,41,1.3)-c(0,0,20.8,38.85,2)
for i in [-1,1]:
 pad=profile([(0,14.4),(1.6,16),(4.9,16),(5.9,15)])
 cup=pad+profile([(5.8,14),(7.7,15.8),(10,15.8),(12,14.4),(12.9,12)])
 cap=profile([(12.8,11.3),(14,11.3),(14.6,10.45)])
 cap-=c(0,0,14.14,9.48,1)-c(0,0,14,8.48,1.5)
 for x,h in [(-5,4),(-2.5,9),(0,14),(2.5,7),(5,4)]:cap-=b(x,0,14.5,1.32,h,1.4)
 pad=(cup+cap).rotate((0,i*90,0)).translate((31.4*i,0,20.5))
 yoke=b(34*i,16,23,5.2,12,18)
 phones+=(pad+yoke)^b(0,0,12,105,82,40)
# Keep all visible sculpting. Fused boots and laces no longer need glue.
torso=coat
for name,(piece,_,_) in parts.items():
 if name.startswith(('08','09','12')):torso+=piece

def assembly(variant):
 assert variant in ('A','B')
 return {'01'+variant+'_head':(body+guide(variant=='B'),milk,(0,0,0)),
         '02_back':(lid,ink,(180,0,0)), '03_face':(mask,ink,(0,0,0)),
         '04_headphones':(phones,ink,(180,0,0)), '05_hoodie':(torso,red,(90,0,0))}
