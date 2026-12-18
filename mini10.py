"""Mini 10: continuous printable bevel, no separate decorative lip."""
from mini09 import head as h9, P, mesh
from mini08 import Y, c
from manifold3d import Manifold as M

# Fill the old undercut, then machine a concentric 0.6:1 taper. On the bed
# the radius is 18.59; at z=0.2 it blends into the 17.15 mm clear bore.
stock=h9+c(0,Y,-2.2,19.3,2.7)
bevel=M.cylinder(2.6,18.71,17.15,quality=144).translate((0,Y,-2.4))
head=stock-(bevel+c(0,Y,0,17.15,1.2))
OUT=P/'Mini10'

if __name__=='__main__':
    import a1, tempfile, os, trimesh as tm
    from pathlib import Path
    from check_mini10 import verify
    verify(head)
    a1.OUT=OUT
    (OUT/'STL').mkdir(parents=True,exist_ok=True)
    t=mesh(head)
    t.apply_translation(-t.bounds[0])
    dest=OUT/'STL/01_head.stl'
    t.export(dest)
    loaded=tm.load(dest)
    assert loaded.is_volume and loaded.body_count==1
    with tempfile.TemporaryDirectory(dir=os.environ.get('BEATNIK_TEMP')) as tmp:
        folder=Path(tmp).resolve()
        a1.settings(folder)
        a1.project(folder,'Mini10-Head-A1',[('01',101.6,100,0)],[0])
