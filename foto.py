from render_cad import *
from functools import partial
parts.update(display())
shot=partial(shot,parts=parts)
canvas=Image.new('RGB',(1800,1020),'#f4f1e9');d=ImageDraw.Draw(canvas)
def txt(x,y,s,size,col='#21273b',bold=True):d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'arial')+'.ttf',size),fill=col)
txt(66,38,'BEATNIK  /  C3',52);txt(68,107,'ESP32-C3 SuperMini    +    GC9A01   1,28″',26,bold=False);txt(1460,58,'STUDIO    /    04',31,'#ce3d2c')
for x,y,s,angle,pitch,sc in [(30,140,820,24,-8,64),(867,187,450,0,0,63),(1318,187,450,151,-11,65)]:
 im=shot(angle,pitch,s*2,sc).resize((s,s),Image.Resampling.LANCZOS);sh=Image.new('L',canvas.size);ImageDraw.Draw(sh).ellipse((x+s*.2,y+s*.88,x+s*.8,y+s*.96),60);canvas.paste('#433a34',(0,0,*canvas.size),sh.filter(ImageFilter.GaussianBlur(s*.025)));canvas.paste(im,(x,y),im)
txt(930,700,'01   /   ČELO',24);txt(1390,700,'02   /   USB-C',24);d.line((930,780,1700,780),'#bab4aa',2);txt(930,812,'91,4 × 107 × 60,2 mm',37);txt(930,875,'Náhled z CAD  •  výraz očí je ilustrace',25,bold=False);canvas.save(P/'Beatnik.png')
# Public cover. Real geometry; only the pixels on the display are simulated.
w,h=1600,880
y,x=np.mgrid[0:h,0:w];v=np.exp(-((x-1100)**2+(y-375)**2)/245000)
bg=np.array([13,17,26])+v[:,:,None]*[44,54,67]
bg+=np.clip((y-680)/36,0,1)[:,:,None]*[8,9,11]
bg-=np.exp(-((x-1115)**2/76000+(y-781)**2/600))[:,:,None]*[34,39,47]
canvas=Image.fromarray(np.uint8(np.clip(bg,0,255)));d=ImageDraw.Draw(canvas)
im=shot(23,-7,1960,61).resize((846,846),Image.Resampling.LANCZOS);canvas.paste(im,(694,-1),im)
txt(94,103,'STUDIO   /   04',27,'#ffb04e');txt(85,264,'Beatnik',148,'#fff3da');txt(94,454,'Malý parťák na stůl.',47,'#ffffff',False)
d.rounded_rectangle((96,569,178,575),3,fill='#fc5035');txt(94,617,'ESP32-C3   +   GC9A01',30,'#d7e1ed');txt(94,673,'3D tisk    /    107 mm    /    USB-C',25,'#a2adbc',False)
canvas.save(P/'cover.png')
# Exploded view: the same translations as in Assembly.glb.
for key in list(display()):del parts[key]
for key,(m,col,rot) in list(parts.items()):parts[key]=(m.translate(exploded(key)),col,rot)
canvas=Image.new('RGB',(1740,1250),'#f4f1e9');d=ImageDraw.Draw(canvas)
im=shot(48,-18,2400,105).resize((1300,1300),Image.Resampling.LANCZOS)
canvas.paste(im,(-5,-38),im)
txt(55,40,'BEATNIK    /    04',35);txt(1265,142,'Sestava',55)
for i,(ref,label) in enumerate([('01    +    02','Hlava a víko'),('03    04    11','Lem, štít a clona'),('05    06    07','Sluchátka'),('08    +    09','Boty a tlapky'),('10    +    12','Mikina a šňůrky')]):
 y=292+i*159;d.line((1265,y,1655,y),'#c4bcb0',2);txt(1265,y+23,ref,24,'#b43121');txt(1265,y+65,label,32,bold=False)
txt(1265,1128,'17 dílů    /    varianta A',24)
canvas.save(P/'Assembly.png')