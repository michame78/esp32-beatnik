from render_cad import *
from easy import assembly,OUT
model=assembly('A');scene=tm.Scene()
for key,(m,col,_) in model.items():
 t=mesh(m);t.visual.face_colors=list(bytes.fromhex(col[1:]))+[255];t.apply_scale(.001)
 t.apply_transform(tm.transformations.rotation_matrix(np.pi,[0,1,0]));scene.add_geometry(t,node_name=key,geom_name=key)
scene.export(OUT/'EasyPrint.glb');q=tm.load_scene(OUT/'EasyPrint.glb');assert len(q.geometry)==5;print(q.extents*1000)
canvas=Image.new('RGB',(1740,1030),'#f4f1e9');d=ImageDraw.Draw(canvas)
def text(x,y,s,size,col='#21273b',bold=True):
 d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'arial')+'.ttf',size),fill=col)
text(68,45,'BEATNIK    /    EASY PRINT',48);text(1300,55,'BAMBU LAB    /    A1',30,'#c73824')
def draw(x,y,w,items,yaw,pitch,scale):
 im=shot(yaw,pitch,w*2,scale,items,'03').resize((w,w),Image.Resampling.LANCZOS);canvas.paste(im,(x,y),im)
draw(10,125,846,{**model,**display()},27,-9,63)
text(926,170,'Pět dílů, tři barvy',57);text(930,247,'Jedna deska s AMS Lite nebo tři po barvách.',29,bold=False)
spread={}
for k,(m,col,rot) in model.items():
 shift={'01':(0,0,0),'02':(0,0,62),'03':(0,0,-64),'04':(0,58,0),'05':(0,-29,0)}[k[:2]]
 spread[k]=(m.translate(shift),col,rot)
draw(925,306,712,spread,56,-17,116)
canvas.save(OUT/'EasyPrint.png')
