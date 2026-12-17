from mini06 import model,OUT6,hardware
from render_cad import shot,Image,ImageDraw,ImageFont,c,np
from easy import assembly
canvas=Image.new('RGB',(1540,1130),'#f4f1e9');d=ImageDraw.Draw(canvas)
def title(x,y,t,k,col='#1a2539'):
 d.text((x,y),t,font=ImageFont.truetype('arialbd.ttf',k),anchor='mm',fill=col)
def place(x,y,S,scale,items,angle=0,pitch=0):
 pic=shot(angle,pitch,S*2,scale,items,'03').resize((S,S),Image.Resampling.LANCZOS);canvas.paste(pic,(x-S//2,y-S//2),pic)
def front(m,x,floor):
 a={**m,'lcd':(c(0,0,2.2,17.6,.1),'#060712',None)}
 y=815+round(6*floor);place(x,y+78,720,60,a)
 face=Image.open('firmware/eyes.png').crop((300,24,540,264)).resize((194,194),Image.Resampling.LANCZOS)
 mask=Image.new('L',(194,194));ImageDraw.Draw(mask).ellipse((1,1,192,192),fill=255);canvas.paste(face,(x-97,y-97),mask)
title(770,60,'BEATNIK    /    MINI 06',48);title(770,117,'Stejný displej 1,28″    •    stejné měřítko',26,'#59677a')
for j,m in enumerate([assembly('A'),model]):
 boxes=np.array([p.bounding_box() for p,*_ in m.values()]);dim=boxes[:,3:].max(0)-boxes[:,:3].min(0);print(dim)
 x=385+j*770;d.ellipse((x-201,803,x+201,831),fill='#dbd6cd');front(m,x,boxes[:,1].min());title(x,887,['Easy Print 05','Mini 06'][j],40,['#273249','#bf342b'][j]);title(x,943,('%.1f × %.1f mm'%(dim[0],dim[1])).replace('.',','),30)
d.line((770,185,770,970),fill='#c7c4c0',width=2);title(770,1055,'Barvy pro rozlišení dílů    /    zkušební 3MF používá jediný filament',24,'#59677a');canvas.save(OUT6/'Mini06.png')
canvas=Image.new('RGB',(1680,1050),'#f4f1e9');d=ImageDraw.Draw(canvas)
title(840,60,'MINI 06    /    MONTÁŽ',44)
for i,(keys,angle,pitch,scale,lab) in enumerate([(['01','03'],-170,-12,40,'01 + 03   /   zajištění displeje'),(['02'],37,-26,40,'02   /   otevřený držák C3'),(['04'],131,-13,46,'04   /   sluchátka'),(['05'],-31,-10,38,'05   /   mikina')]):
 x=440+800*(i%2);y=319+454*(i//2);m={}
 for k in keys:
  obj,col,_=model[k];off=[0,0,-12,0][i];m[k]=(obj.translate((0,[-13,-13,-22,22][i],off)),['#f5d6a5','#476b87','#38495b','#dd4832'][i] if k!='03' else '#d95a2e',None)
 if not i:m['pcb']=(hardware['LCD'].translate((0,-13,0)),'#337592',None)
 place(x,y,406,scale,m,angle,pitch);title(x,y+204,lab,26)
canvas.save(OUT6/'Montaz.png')
