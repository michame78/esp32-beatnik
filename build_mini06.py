"""Generate Mini06 STLs and a single unsliced mono A1 project."""
import tempfile, os
import a1
from mini06 import model, mesh, OUT6
from pathlib import Path
import trimesh as tm

if __name__=='__main__':
    a1.OUT=OUT6
    (OUT6/'STL').mkdir(parents=True,exist_ok=True)
    names=['head','usb','lcd','phones','hoodie']
    for (key,(solid,col,rot)),label in zip(model.items(),names):
        t=mesh(solid.rotate(rot));t.apply_translation(-t.bounds[0]);f=OUT6/'STL'/(key+'_'+label+'.stl');t.export(f)
        t=tm.load(f);assert t.is_volume and t.body_count==1
    with tempfile.TemporaryDirectory(dir=os.environ.get('BEATNIK_TEMP')) as tmp:
        folder=Path(tmp).resolve();a1.settings(folder)
        a1.project(folder,'Mini06-A1-Mono',[('01',34,48,0),('02',102,48,0),('03',170,54,0),
                                            ('04',44,135,0),('05',153,134,0)],[0])
