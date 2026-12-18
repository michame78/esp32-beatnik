from mini08 import model,board,OUT,Y,b,c,head,keeper,back,hoodie,arms,guide
from render_cad import shot,Image,ImageDraw,ImageFont
canvas=Image.new('RGB',(1570,800),'#f4f1ea');d=ImageDraw.Draw(canvas)
def text(x,y,t,k,col='#202939'):
 d.text((x,y),t,font=ImageFont.truetype('arialbd.ttf',k),anchor='mm',fill=col)
text(760,58,'BEATNIK MINI 08    /    GC9A01    •    BEZ ŠROUBKŮ',38)
items={**model,'display':(c(0,Y,2.25,17.35,.1),'#000000',None)}
pic=shot(0,0,1200,50,items,'03').resize((600,600),Image.Resampling.LANCZOS);canvas.paste(pic,(0,104),pic)
face=Image.open('firmware/eyes.png').crop((300,24,540,264)).resize((194,194),Image.Resampling.LANCZOS)
mask=Image.new('L',(194,194));ImageDraw.Draw(mask).ellipse((1,1,192,192),fill=255);canvas.paste(face,(203,round(404-6*(Y+13))-97),mask)
def place(x,y,n,angle,pitch,scale,items):
 pic=shot(angle,pitch,n*2,scale,items,'03').resize((n,n),Image.Resampling.LANCZOS);canvas.paste(pic,(x-n//2,y-n//2),pic)
# Colour the catches separately to explain a single printed part.
parts={'02':(guide.translate((0,-15,-8)),'#577591',None)}
for i in [-1,1]:parts[str(i)]=(arms[i].translate((0,-15,-8)),'#e76527',None)
place(803,395,500,28,-34,40,parts)
place(1305,389,490,-9,-5,34,{'05':(hoodie.translate((0,21,0)),'#e44732',None)})
for x,t in [(300,'Stejné usazení displeje'),(805,'Pevná opěra a boční západky'),(1300,'Srdce zapuštěné do mikiny')]:text(x,715,t,26)
canvas.save(OUT/'Mini08.png')
