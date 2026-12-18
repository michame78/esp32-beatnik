from mini07 import model,board,OUT,Y,b,c,head,keeper,gauge
from render_cad import shot,Image,ImageDraw,ImageFont
canvas=Image.new('RGB',(1520,780),'#f4f1ea');d=ImageDraw.Draw(canvas)
def text(x,y,t,k,col='#202939'):
 d.text((x,y),t,font=ImageFont.truetype('arialbd.ttf',k),anchor='mm',fill=col)
text(760,58,'BEATNIK MINI 07    /    GC9A01    •    38 × 45,5 mm',38)
items={**model,'display':(c(0,Y,2.25,17.35,.1),'#000000',None)}
pic=shot(0,0,1200,50,items,'03').resize((600,600),Image.Resampling.LANCZOS);canvas.paste(pic,(0,104),pic)
face=Image.open('firmware/eyes.png').crop((300,24,540,264)).resize((194,194),Image.Resampling.LANCZOS)
mask=Image.new('L',(194,194));ImageDraw.Draw(mask).ellipse((1,1,192,192),fill=255);canvas.paste(face,(203,round(404-6*(Y+13))-97),mask)
for i in [0,1]:
 off=(0,-13,9)
 def part(m,color):return (m.translate(off),color,None)
 scene={'base':part(head if i else gauge,'#f1d7ae'),'board':part(board,'#29859b'),'03':part(keeper,'#e55b36')}
 for j in range(-3,4):
  scene[str(j)]=part(b(j*2.54,Y-24.74,9,.64,.64,7),'#ffbd42')
  scene['p'+str(j)]=part(b(j*2.54,Y-24.74,6.85,2.5,2.5,2.5),'#2d3340')
 pic=shot(180 if not i else 155,-5 if not i else -13,960,36 if not i else 41,scene,'03').resize((480,480),Image.Resampling.LANCZOS)
 canvas.paste(pic,(526+495*i,150),pic)
for x,t in [(300,'Stejné tělo a sluchátka'),(766,'Měrka • piny dolů'),(1261,'Hlava • pohled zezadu')]:text(x,704,t,26)
canvas.save(OUT/'Mini07.png')
