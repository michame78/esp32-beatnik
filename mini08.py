"""Mini 08: screwless back and LCD lock, recessed heart. Units: mm."""
from mini07 import model as prev, hardware, Y, board, lcd, keeper, arc, mesh, b, c, P, H, milk, red, ink, up
from easy import torso, rr
OUT=P/'Mini08'
head=prev['01'][0]
# Strip the complete old tray, including both upper lips and the spring.
guide=prev['02'][0]-b(0,6,19.95,25,15,40.1)
# A rigid 5.6 mm centre bed, 0.4 mm for nonconductive mounting tape.
# Full-width end wall ties both side rails to the bed. Two open channels for headers.
guide+=b(0,3.4,27.2,9.6,5.6,26.4)
guide+=b(0,4.7,14.95,24.4,8.2,3.1)
for i in (-1,1):
    guide+=b(i*10.8,5.15,27.05,2.8,9.1,26.9)
    guide+=H([b(i*10.8,4,34,2.8,6,.4),b(i*12,4,40,5.2,6,.5)])
guide-=b(0,9.6,43.25,15,8,7)
arms={}
for s in (-1,1):
    # The old ring locates on two integral pins. Load ends on the old hard stops.
    x=s*22.2
    head+=c(x,Y,1.3,.91,6.12)+c(x,Y,7.4,.70,.32)
    guide+=c(x,Y,8.23,2.13,32.22)
    # Rear alignment pins take side loads when plugging in the USB cable.
    for t in (-1,1):
        x,y=s*19.5,t*14.9
        head-=c(x,y,36,1.85,5)
        guide+=c(x,y,37.4,1.48,5.2)
    # Window hidden by the removable ear cup. 0.30 axial play at the tooth.
    head-=b(25*s,-5,18.3,6,7.4,6)
    beam=b(22.85*s,-5,28.35,1.5,6.2,24.3)
    root=H([b(22.85*s,-5,36.4,1.5,6.2,.3),b(22*s,-5,40.1,3.2,6.2,.5)])
    tooth=H([b(22.85*s,-5,16.3,1.5,6.2,.2),b(23.55*s,-5,19.65,2.9,6.2,1.9),
             b(23.45*s,-5,20.9,2.7,6.2,.2)])
    arms[s]=beam+tooth+root
back=guide+arms[1]+arms[-1]
# Build the original sweater without the small, exposed 06 heart.
hoodie=torso.scale((.77,.68,.82)).translate((0,-29*.85+29*.68,2))
hoodie-=c(0,0,-10,30.25,58)^b(0,-4.65,20,54,40,65)
for x,z in [(-7.7,8.56),(7.7,29.06)]:hoodie+=up(x,-25.15,z,1.9,2.1)
# Solid bib runs into both the collar and the belly. Heart is a void, not a pendant.
patch=H([rr(11,10,3,-2.35,.35).translate((0,-35.9,0)),
         rr(14,14,4,2,4.4).translate((0,-36,0)),b(0,-42,2.8,7,3,7.6)])
heart=H([c(-1.85,-34.9,-4,2.12,2.55),c(0,-38.9,-4,.42,2.55)])
heart+=heart.mirror((1,0,0))
hoodie=(hoodie+patch)-heart
model={'01':(head,milk,(0,0,0)), '02':(back,ink,(180,0,0)),
       '03':(keeper,ink,(0,0,0)), '04':(arc,ink,(180,0,0)), '05':(hoodie,red,(90,0,0))}

# A one-sided test catch in the same print orientation as the full assembly.
wall=(head^b(25,-5,25,2.8,26,30))+b(23,-5,11,14,28,2)
# Stiffen both margins without obstructing the release window or the hook base.
for y in (-15,5):wall+=b(27,y,25,5,4,30)
lever=(back^b(22,-5,29.3,9,10,26.8))+b(21,-5,41.8,14,14,1.6)