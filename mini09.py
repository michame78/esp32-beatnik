"""Mini 09: replacement front shell only. Coordinates as in Mini 08, mm."""
from mini08 import head as original, P, mesh
from mini06 import clip, shell
from easy import profile

# Add material only outside the existing envelope. Keep the PCB seat and
# connector relief untouched. The flare is shallower than 45 degrees.
flare=profile([(-2.2,25.75),(.75,28.35),(1.8,29.03),(2.4,29.35),
               (3.5,29.57),(5,29.65),(9,29.7)])^clip
head=original+(flare-shell)
OUT=P/'Mini09'

if __name__=='__main__':
    import a1, tempfile, os, trimesh as tm
    from pathlib import Path
    from check_mini09 import verify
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
        a1.project(folder,'Mini09-Head-A1',[('01',101.6,100,0)],[0])
