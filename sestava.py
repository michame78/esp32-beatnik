from illustration import *
for name,components,spread in [('Beatnik',parts,False),('Studio04',{**parts,**display()},False),('Assembly',parts,True)]:
 s=tm.Scene()
 for k,(m,col,_) in components.items():
  t=mesh(m.translate(exploded(k)) if spread else m)
  t.visual.face_colors=list(bytes.fromhex(col[1:]))+[255]
  t.apply_scale(.001);t.apply_transform(tm.transformations.rotation_matrix(np.pi,[0,1,0]))
  s.add_geometry(t,geom_name=k,node_name=k)
 f=P/(name+'.glb');s.export(f);q=tm.load_scene(f)
 print(name,len(q.geometry),q.extents*1000);assert len(q.geometry)==len(components)
