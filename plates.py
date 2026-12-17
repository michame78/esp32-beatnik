"""Neutral 3MF geometry, not slicer profiles. Run after beatnik.py."""
from pathlib import Path
from itertools import combinations
import numpy as np
import trimesh as tm
import lib3mf
P=Path(__file__).parent
out=P/'plates';out.mkdir(exist_ok=True)
wrapper=lib3mf.get_wrapper()
def plate(name,items):
    doc=wrapper.CreateModel();bounds=[];names=[]
    for key,x,y in items:
        f,=P.glob(key+'*.stl'); names.append(f.stem)
        t=tm.load(f); assert t.is_volume and t.body_count==1
        t.apply_translation([x,y,0]-t.bounds[0]); t.units='mm'
        bounds.append(t.bounds[:,:2])
        obj=doc.AddMeshObject();obj.SetName(f.stem)
        vertices=[lib3mf.Position(tuple(v)) for v in t.vertices.tolist()]
        faces=[lib3mf.Triangle(tuple(v)) for v in t.faces.tolist()]
        obj.SetGeometry(vertices,faces)
        doc.AddBuildItem(obj,wrapper.GetIdentityTransform())
    assert np.min(bounds)>=5 and np.max(bounds)<=175
    for a,b in combinations(bounds,2):
        assert np.any(a[1]+4<=b[0]) or np.any(b[1]+4<=a[0]),(name,a,b)
    f=out/(name+'.3mf');doc.QueryWriter('3mf').WriteToFile(str(f.resolve()))
    model=wrapper.CreateModel();reader=model.QueryReader('3mf');reader.ReadFromFile(str(f.resolve()))
    assert reader.GetWarningCount()==0 and model.GetBuildItems().Count()==len(items)
    it=model.GetMeshObjects(); count=0
    while it.MoveNext():
        obj=it.GetCurrentMeshObject();assert obj.IsManifoldAndOriented();count+=1
    assert count==len(items);print(name,count,'manifold')
    return set(names)
cream=[('03',91,49),('12_snurka_L',96,120),('12_snurka_P',111,120)]
a=plate('1A-cream-round',[('01A',18,49)]+cream)
b=plate('1B-cream-rect',[('01B',18,49)]+cream)
red=plate('2-red',[('10',25,58),('08_teniska_L',105,58),('08_teniska_P',138,58),('09_vzorek_L',108,93),('09_vzorek_P',140,93)])
black=plate('3-graphite',[('02',15,12),('04',94,12),('05',15,84),('06_musle_L',95,82),('06_musle_P',137,82),('07_beat_L',16,122),('07_beat_P',47,122),('11',94,125)])
assert len(a|red|black)==len(b|red|black)==17
assert a|b|red|black=={p.stem for p in P.glob('[0-9]*.stl')}
plate('0-fit-only',[('test_A',24,50),('test_B',79,50),('test_USB',133,50),('11',26,106)])
