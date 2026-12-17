from beatnik import *
import moderngl as gl
from PIL import Image,ImageDraw,ImageFont,ImageColor,ImageFilter
from scipy.spatial.transform import Rotation
from scipy.ndimage import gaussian_filter
ctx=gl.create_standalone_context();ctx.enable(gl.DEPTH_TEST)
pr=ctx.program(vertex_shader="""#version 330
in vec3 p;in vec3 rgb;out vec3 tint;void main(){gl_Position=vec4(p,1);tint=rgb;}""",fragment_shader="""#version 330
in vec3 tint;out vec4 frag;void main(){frag=vec4(tint,1);}""")
from illustration import display,exploded

def shot(yaw,pitch,sz,scale,parts,highlight="04"):
 rot=Rotation.from_euler('yx',[yaw,pitch],degrees=True).as_matrix().T
 fb=ctx.framebuffer([ctx.texture((sz,sz),3)],ctx.depth_texture((sz,sz)));fb.use();fb.clear(.95,.94,.91,1,depth=1)
 for k,(m,col,_) in parts.items():
  a=mesh(m);p=((a.triangles-[0,-13,16])@rot)/[scale,scale,110];n=a.face_normals@rot
  light=.68+.41*np.maximum(0,n@[-.46,.7,-.54])+.15*np.maximum(0,n@[.9,.35,.2])
  if k.startswith(('eye','cheek','smile')):light[:]=1.1
  rgb=np.clip(light[:,None]*np.array(ImageColor.getrgb(col))/255,0,1)
  if k.startswith(highlight):
   spec=np.maximum(0,n@[-.42,.64,-.64])**14
   rgb+=spec[:,None]*np.array([.13,.16,.19])
  data=np.column_stack([p.reshape(-1,3),rgb.repeat(3,0)]).astype('f4');buf=ctx.buffer(data);vao=ctx.simple_vertex_array(pr,buf,'p','rgb');vao.render();vao.release();buf.release()
 pic=np.frombuffer(fb.read(components=3),np.uint8).reshape(sz,sz,3).astype(float);z=np.frombuffer(fb.read(attachment=-1,components=1,dtype='f4'),np.float32).reshape(sz,sz)*220
 mask=z<210;ao=0
 for j in [3,9,24,52]:
  for axis in (0,1):
   for sign in (-1,1):
    dz=z-np.roll(z,j*sign,axis);ao+=np.clip(dz/(j*.11),0,1)*np.exp(-abs(dz)/20)
 ao=gaussian_filter(ao,2);pic*=np.clip(1-.046*ao,.48,1)[:,:,None]
 amber=((pic[:,:,0]>150)&(pic[:,:,1]>90)&(pic[:,:,2]<60)).astype('f')
 bloom=gaussian_filter(amber,sz*.009)*.32+gaussian_filter(amber,sz*.025)*.31
 pic+=bloom[:,:,None]*[158,83,19]
 im=Image.fromarray(np.uint8(pic.clip(0,255)));im.putalpha(Image.fromarray(mask.astype('uint8')*255));return im.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
