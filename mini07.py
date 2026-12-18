"""Mini 07: 38 x 45.5 GC9A01 with 22.92 mm connector tongue. Units: mm."""
from mini06 import shell,inside
from mini06 import b,c,up,mesh,back,arc,hoodie,milk,ink,red,P,hardware as old_hw
from beatnik import H
Y=5.15
# Front of glass on z=2.4. Use upper TFT thickness and the complete rectangular tongue.
# Full SMD envelope is separate: other than the narrow rear PCB edge no contact allowed.
board=c(0,Y,4,19,1.6)+b(0,Y-26.5+11.32/2,4.8,22.92,11.32,1.6)
bl=c(0,Y,2.4,17.85,1.6)+b(0,Y-18.7,3.2,22.92,3.4,1.6)
tails=b(0,Y-24.74,2.8,19.5,3.2,2.4)
plug=b(0,Y-24.74,16.6,20,3.7,22)
lcd=board+bl+tails+plug
OUT=P/'Mini07'
# Preserve the lid, yokes and hoodie interfaces of Mini 06 exactly.
head=(shell+c(0,Y,-2.2,20.25,4.4))-inside-c(0,Y,-3,17.15,7)
head-=c(0,Y,-3,18.3,1.7)
# Relief under solder tails: no board load on the 7-pin row.
head-=b(0,Y-24.65,2.1,21.2,4.4,2.3)
# Keep a slot for both the lower BL extension and tab; symmetric side guides.
head+=(c(0,Y,2.25,20.8,3.55)-c(0,Y,2,19.5,5))-b(0,Y-20,5,25,16,9)
for i in [-1,1]:head+=b(i*12.82,Y-23,4,1.55,5.4,3.4)
stop=6.0
keeper=(c(0,Y,stop,20.6,2.2)-c(0,Y,5,18.15,4))-b(0,Y-20,7,28,20,6)
for i in [-1,1]:
 x=i*22.2
 head-=c(x,Y,stop,2.85,36)
 head+=c(x,Y,2.1,2.42,stop-2.1)
 head-=c(x,Y,1.35,.85,6)
 keeper+=H([c(x,Y,stop,2.45,2.2),c(i*20,Y,stop,1.6,2.2)])
 keeper-=c(x,Y,5,1.22,5)
 for j in [-1,1]:
  x,y=i*19.5,j*14.9
  post=c(x,y,2,3.55,38)-c(0,Y,1.9,19.95,39)
  head=(head+post)-c(x,y,30,.85,12)
  keeper-=c(x,y,4,4.05,6)-c(0,Y,3.8,19.5,7)
for x,z in [(-7.7,8.56),(7.7,29.06)]:head-=up(x,-25,z,2.25,2.45)
# Gauge uses the actual front slice, keeping stops and pilot depth for both screws.
gauge=head^b(0,0,3.4,70,70,5.6)
model={'01':(head,milk,(0,0,0)), '03':(keeper,ink,(0,0,0)),
       '02':(back,ink,(180,0,0)),'04':(arc,ink,(180,0,0)),'05':(hoodie,red,(90,0,0))}
hardware={k:v for k,v in old_hw.items() if k.startswith('ESP')}
hardware.update({'LCD':lcd,'SMD':c(0,Y,5.6,17.7,1.2)})
