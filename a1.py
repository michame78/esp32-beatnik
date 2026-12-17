"""Build native Bambu Studio projects locally; output never contains a sliced toolpath."""
from easy import *
import json, tempfile, subprocess, zipfile, lib3mf
import xml.etree.ElementTree as ET
studio=Path('C:/Program Files/Bambu Studio')
profiles=studio/'resources/profiles/BBL'
def load(name):
 f=next(profiles.rglob(name+'.json'));a=json.loads(f.read_text(encoding='utf-8'));d=load(a['inherits']) if a.get('inherits') else {}
 for k in a.get('include',[]): d.update(load(k))
 d.update(a)
 for k in ['inherits','include']:d.pop(k,None)
 return d
def settings(folder):
    for name,key,filename in [('Bambu Lab A1 0.4 nozzle','printer_settings_id','printer'),('0.20mm Standard @BBL A1','print_settings_id','process'),('Bambu PLA Basic @BBL A1','filament_settings_id','pla')]:
     p=load(name);p[key]=[name] if filename=='pla' else name
     if filename=='process':p.update(wall_loops='3',enable_support='1',support_type='tree(auto)',sparse_infill_density='15%',sparse_infill_pattern='gyroid')
     if filename=='pla':
      for i,color in enumerate(['#FFF0D4','#242632','#E43A29']):
       p['filament_colour']=[color];(folder/f'pla{i}.json').write_text(json.dumps(p),encoding='utf-8')
     else:(folder/(filename+'.json')).write_text(json.dumps(p),encoding='utf-8')

wrapper=lib3mf.get_wrapper()
def project(folder,name,layout,slots):
    doc=wrapper.CreateModel();boxes=[];mapping={}
    for key,x,y,filament in layout:
        f,=(OUT/'STL').glob(key+'*.stl');t=tm.load(f)
        mapping[f.stem]=slots.index(filament)+1
        t.apply_translation([x,y,0]-t.bounds[0]);boxes.append(t.bounds[:,:2])
        obj=doc.AddMeshObject();obj.SetName(f.stem)
        obj.SetGeometry([lib3mf.Position(tuple(v)) for v in t.vertices.tolist()],
                        [lib3mf.Triangle(tuple(v)) for v in t.faces.tolist()])
        assert obj.IsManifoldAndOriented();doc.AddBuildItem(obj,wrapper.GetIdentityTransform())
    assert np.min(boxes)>10 and np.max(boxes)<245
    for a,d in combinations(boxes,2):
        assert np.any(a[1]+10<=d[0]) or np.any(d[1]+10<=a[0])
    doc.QueryWriter('3mf').WriteToFile(str(folder/'layout.3mf'))
    subprocess.run([str(studio/'bambu-studio.exe'),'--arrange','0','--orient','0','--outputdir',str(folder),
        '--load-settings','printer.json;process.json','--load-filaments',';'.join(f'pla{i}.json' for i in slots),
        '--export-3mf','native.3mf','layout.3mf'],cwd=folder,check=True,timeout=100)
    with zipfile.ZipFile(folder/'native.3mf') as z: blobs={n:z.read(n) for n in z.namelist()}
    xml='Metadata/model_settings.config';cfg=ET.fromstring(blobs[xml]);assert len(cfg.findall('object'))==len(layout)
    for obj in cfg.findall('object'):
        meta={t.get('key'):t for t in obj.findall('metadata')}
        meta['extruder'].set('value',str(mapping[meta['name'].get('value')]))
        item=ET.SubElement(cfg.find('plate'),'model_instance')
        for k,v in [('object_id',obj.get('id')),('instance_id','0'),('identify_id',str(100+int(obj.get('id'))))]:
            ET.SubElement(item,'metadata',key=k,value=v)
    blobs[xml]=ET.tostring(cfg,encoding='utf-8',xml_declaration=True)
    p=json.loads(blobs['Metadata/project_settings.config'])
    assert p['printer_model']=='Bambu Lab A1' and p['nozzle_diameter']==['0.4']
    assert len(p['filament_colour'])==len(slots) and p['enable_support']=='1'
    with zipfile.ZipFile(OUT/(name+'.3mf'),'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in blobs.items():
            assert not n.endswith('.gcode') and b'Users/' not in data and b'Users\\' not in data
            z.writestr(n,data)
    print(name,mapping,p['filament_colour'])

if __name__=='__main__':
    (OUT/'STL').mkdir(parents=True,exist_ok=True)
    for k,(m,col,rot) in {**assembly('A'),**assembly('B')}.items():
        t=mesh(m.rotate(rot));t.apply_translation(-t.bounds[0]);f=OUT/'STL'/(k+'.stl');t.export(f)
        t=tm.load(f);assert t.is_volume and t.body_count==1
    with tempfile.TemporaryDirectory(dir=__import__("os").environ.get("BEATNIK_TEMP")) as tmp:
        folder=Path(tmp).resolve();settings(folder)
        for v in 'AB':
            project(folder,'AMS-'+v,[('01'+v,20,38,0),('02',98,38,1),('03',177,38,1),
                                  ('04',34,123,1),('05',149,123,2)],[0,1,2])
            project(folder,'Solo-1'+v+'-cream',[('01'+v,97,96,0)],[0])
        project(folder,'Solo-2-graphite',[('02',52,48,1),('03',142,48,1),('04',82,134,1)],[1])
        project(folder,'Solo-3-red',[('05',94,98,2)],[2])
