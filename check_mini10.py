"""Check every printing layer around the display, not just the centreline."""
from mini09 import head as h9
from mini08 import Y, c, mesh, hardware, model
import numpy as np

def verify(head):
    # Sample the entire inner contour. Limit inward steps per 0.20 mm layer.
    last=None
    for z in np.arange(-2.199,1.21,.2):
        contours=head.slice(float(z)).to_polygons()
        rim=min(contours,key=lambda p:abs(np.linalg.norm(p-[0,Y],axis=1).mean()-17.8))
        radii=np.linalg.norm(rim-[0,Y],axis=1)
        assert np.ptp(radii)<.015,(z,radii.min(),radii.max())
        radius=radii.mean()
        if last is not None:assert -.001<=last-radius<.16,(z,last,radius)
        last=radius
    assert last is not None and abs(last-17.15)<.005
    # No changes outside the cosmetic zone; retain the Mini09 reinforced shell.
    zone=c(0,Y,-2.21,19.5,3.2)
    assert ((h9-head)-zone).volume()<.001 and ((head-h9)-zone).volume()<.001
    assert (head^c(0,Y,-3,17.14,5.4)).volume()<.001
    for k,obj in hardware.items():assert (head^obj).volume()<.001,k
    for k,(part,*_) in model.items():
        if k!='01':assert (part^head).volume()<.001,k
    t=mesh(head)
    assert t.is_volume and t.body_count==1
    print('Circular bevel, aperture, Mini09 shell and Mini08 assembly OK')

if __name__=='__main__':
    from mini10 import head
    verify(head)
