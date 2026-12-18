"""Generate Mini08 STLs and a single unsliced mono A1 project."""
import tempfile, os
import a1
from mini08 import model, mesh, OUT, wall, lever
from pathlib import Path
import trimesh as tm

if __name__=='__main__':
    a1.OUT=OUT
    (OUT/'STL').mkdir(parents=True,exist_ok=True)
    names=['head','usb','lcd','phones','hoodie','window','hook']
    for (key,(solid,col,rot)),label in zip({**model,'06':(wall,None,(0,0,0)), '07':(lever,None,(180,0,0))}.items(),names):
        t=mesh(solid.rotate(rot));t.apply_translation(-t.bounds[0]);f=OUT/'STL'/(key+'_'+label+'.stl');t.export(f)
        t=tm.load(f);assert t.is_volume and t.body_count==1
    with tempfile.TemporaryDirectory(dir=os.environ.get('BEATNIK_TEMP')) as tmp:
        folder=Path(tmp).resolve();a1.settings(folder)
        a1.project(folder,'Mini08-C3',[('02',100,98,0)],[0])
        a1.project(folder,'Mini08-Click',[('06',105,118,0),('07',137,118,0)],[0])
        a1.project(folder,'Mini08-Upgrade',[('01',34,48,0),('02',102,48,0),('05',153,134,0)],[0])
        a1.project(folder,'Mini08-A1-Mono',[('01',34,48,0),('02',102,48,0),('03',170,54,0),
                                            ('04',44,135,0),('05',153,134,0)],[0])