from mini08 import head as original, model, hardware, b, mesh, arms, lcd
from mini06 import clip
from easy import c

def verify(head):
    # Insist on a continuous 1.8 mm radial band across the entire weak zone.
    band=(c(0,0,2.4,29.1,6.6)-c(0,0,2.3,27.3,7))^clip
    assert (band-head).volume()<.001, (band-head).volume()
    t=mesh(head)
    assert t.is_volume and t.body_count==1
    assert (original-head).volume()<.001
    assert ((head-original)^c(0,0,-3,22.5,50)).volume()<.001
    for k,(part,*_) in model.items():
        if k!='01':assert (part^head).volume()<.001,(k,(part^head).volume())
    for k,obj in hardware.items():assert (head^obj).volume()<.001,k
    for dz in range(46):
        for part in (lcd,model['03'][0],model['04'][0]):
            assert (head^part.translate((0,0,dz))).volume()<.001
    for s,arm in arms.items():
        assert (head^arm.translate((0,0,.35))).volume()>.1
        for dz in range(27):assert (arm.translate((-s*1.35,0,dz))^head).volume()<.001
    print('Continuous rim, hardware, latch travel and Mini08 mating parts OK')

if __name__=='__main__':
    from mini09 import head
    verify(head)
