"""Mini 06 / round GC9A01, dimensions in mm. +Y up, +Z towards USB."""
from easy import torso, profile, b, c, e, H, rr, up, milk, red, ink, P, mesh
OUT6=P/'Mini06'
sides=(-1,1)
# Broad front rim on bed. Central opening flares towards the viewer.
clip=b(0,6,20,52.8,61.3,60)
shell=profile([(-2.2,22.7),(-1,23.9),(0,24.9),(3,28.2),(9,29.7),(30,29.7),(37,29),(39.9,28.3)])^clip
inside=c(0,0,2.4,27.3,40)^b(0,6,20,48,56.5,50)
head=shell-inside-c(0,0,-3,17.4,7)
head-=c(0,0,-3,21.5,1.55)-c(0,0,-4,20.3,3)
# LCD shoulder and hard stops: the retainer cannot be screwed into the glass.
head+=(c(0,0,2.28,21.5,5.32)-c(0,0,2,20.2,7))-b(0,-20,5,28,15,9)
keeper=(c(0,0,7.8,20.8,2.2)-c(0,0,7,18.05,4))-b(0,-20,9,29,20,5)
back=c(0,0,40,28.3,2.6)^clip
for i in sides:
 x=i*22.35
 head-=c(x,0,7.8,2.85,34)
 head+=c(x,0,2.2,2.18,5.6)
 head-=c(x,0,2.05,.85,7)
 keeper+=H([c(x,0,7.8,2.45,2.2),c(i*20,0,7.8,1.6,2.2)])
 keeper-=c(x,0,7,1.2,4)
 for j in sides:
  x,y=i*19.5,j*14.9
  head+=c(x,y,2,3.55,38)
  head-=c(x,y,30,.85,12)
  back-=c(x,y,39,1.22,5)
# C3 on a central bridge. Both banks open below. End stop and side guides.
# Free end deflects down when inserting the PCB; this ramp locks its far edge.
back+=b(0,5.6,28.35,9.6,2,23.7)
back+=H([b(0,5.55,14.4,8,1.9,.4),b(0,6.1,16.3,9,3,.8)])
for i in sides:
 back+=b(i*10.25,7.2,28.35,1.8,6,23.7)
 # Two hold-down lips touch only the edges near the middle of the board.
 back+=b(i*9.7,9.4,28,2.65,1.5,5)
 for x,l in [(2.4,12),(7.2,16),(12,9)]:back-=rr(2.5,l,1.24,39,5).translate((i*x,-7,0))
back-=b(0,9.6,42,15,8,7)
back-=rr(19,11,2,41.65,2).translate((0,9.6,0))
# Full round cups. A narrow flat along the BACK OF THE BAND only.
arc=(profile([(14,32.6),(16,34),(24,34),(26,32.6)])-c(0,0,10,30.2,20))^b(0,32,20,80,36,28)
for i in [-1,1]:
 cup=profile([(0,11.8),(1.6,13.7),(3.4,14),(4.9,13.3),(5.4,12.4)])+profile([(5.15,11.8),(6.1,13.3),(7.5,13.7),(9,13.4),(10.7,12.3),(11.9,10),(12.3,8.5)])
 cup+=profile([(12.2,8),(12.9,7.8),(13.1,7.2)])
 for x,q in [(-4,3),(-2,6),(0,10),(2,5),(4,3)]:cup-=b(x,0,13,.95,q,1.5)
 arc+=cup.rotate((0,i*90,0)).translate((26.75*i,0,20))
 arc+=H([e(i*29,10,20,2.7,4,5.8),e(i*26.7,17,20,2.4,3.8,5.5)])
# Carve the insertion envelope out of both yokes, not just the static pose.
arc-=c(0,0,-1,30.1,50)^b(0,0,20,53.45,70,50)
# Soft bead and recessed ear pads on the top of the band.
for i in sides:
 ear=e(i*18,29,20,5.8,5.2,4.6)-e(i*18,29.8,15.2,3.55,3.35,2.4)
 arc+=ear-c(0,0,0,30.2,42)
arc=arc^b(0,0,8.5,90,90,49)
# Soft, smaller sweater, paws and raised heart patch. Keep the wide lower sole.
hoodie=torso.scale((.77,.68,.82)).translate((0,-29*.85+29*.68,2))
for i in sides:
 hoodie+=H([e(i*1.7,-34.9,-1.7,2.2,2.25,1.25),e(0,-38,-1.4,.75,.75,.85)])
# Remove legacy pins; wide replacements engage printed sockets.
hoodie-=c(0,0,-10,30.25,58)^b(0,-4.65,20,54,40,65)
for x,z in [(-7.7,8.56),(7.7,29.06)]:
 head-=up(x,-25,z,2.25,2.45)
 hoodie+=up(x,-25.15,z,1.9,2.1)
model={'01':(head,milk,(0,0,0)),'02':(back,ink,(180,0,0)),
       '03':(keeper,ink,(0,0,0)),'04':(arc,ink,(180,0,0)),
       '05':(hoodie,red,(90,0,0))}
hardware={'LCD':c(0,0,2.4,19.75,5.4),'LCD pins':b(0,-15,17.8,20,5,20),
          'ESP board':b(0,7.4,28.5,18,1.6,23),'ESP top':b(0,10.5,28.5,16,4.6,23),
          'ESP USB':b(0,9.6,44,14,7,8)}
for i in sides:hardware['ESP pins'+str(i)]=b(i*7.62,-2.4,28.5,3.1,18,22)
