from beatnik import *
s=tm.Scene()
for k,(m,col,_) in parts.items():
 t=mesh(m);t.visual.face_colors=list(bytes.fromhex(col[1:]))+[255];t.apply_scale(.001);t.apply_transform(tm.transformations.rotation_matrix(np.pi,[0,1,0]));s.add_geometry(t,geom_name=k,node_name=k)
f=P/'Beatnik.glb';s.export(f);q=tm.load_scene(f);print(len(q.geometry),q.extents*1000);assert len(q.geometry)==len(parts)
