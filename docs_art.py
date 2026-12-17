from render_cad import *
from easy import assembly
from pathlib import Path
D=Path(__file__).parent/'docs'
ink='#131b2b';cream='#fff0d4';gold='#ffbb4b';soft='#b8c5d5'
def label(d,x,y,s,size,col=cream,bold=False):
    font=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'arial')+'.ttf',size)
    d.text((x,y),s,font=font,fill=col)

# Orthographic front camera, 5 pixels/mm. Visible aperture diameter 166 px.
scene=assembly('A');scene['lcd']=(c(0,0,2.18,17,.22),'#020407',None)
model=shot(0,0,1280,64,scene,'03').resize((640,640),Image.Resampling.LANCZOS)
y,x=np.mgrid[0:640,0:1400];light=np.exp(-((x-330)**2+(y-280)**2)/105000)
base=Image.fromarray(np.uint8(np.array([13,19,30])+light[:,:,None]*[47,60,78]))
d=ImageDraw.Draw(base);d.ellipse((118,572,558,613),fill='#0a111c')
base.paste(model,(20,-4),model)
label(d,702,81,'ESP32-C3    /    GC9A01    /    3D PRINT',24,gold,True)
label(d,692,132,'Beatnik',133,cream,True)
label(d,705,313,'Pět dílů. 20 výrazů.',43,'#ffffff',True)
label(d,707,383,'Easy Print 05    +    Eyes 0.3',30,soft)
d.line((706,468,1288,468),fill='#405063',width=2)
label(d,706,503,'DEMO',23,soft,True)
names=['CHILL', 'HAPPY', 'CURIOUS', 'FOCUS', 'SLEEP', 'PLAYFUL', 'SURPRISE', 'HEARTS', 'SPARK', 'CAT', 'SAD', 'ANGRY', 'DIZZY', 'ROBOT', 'SHY', 'SUSPICIOUS', 'LAUGH', 'MUSIC', 'FROST', 'PIRATE']
# Use a single palette for all frames, with extra amber and pink swatches.
sample=base.copy();a=ImageDraw.Draw(sample);a.rectangle((0,0,90,90),fill='#ff3283');a.rectangle((92,0,182,90),fill='#ffa821')
for i,col in enumerate(["#66eeff","#56dc93","#cf65ff","#e94327","#83bcff"]):
    a.rectangle((200+90*i,0,288+90*i,90),fill=col)
palette=sample.quantize(240);frames=[]
with open('demo.raw','rb') as f:
    for n in range(len(names)*20):
        pic=base.copy();p=ImageDraw.Draw(pic)
        eyes=Image.frombytes('RGB',(240,240),f.read(240*240*3)).resize((162,162),Image.Resampling.LANCZOS)
        pic.paste(eyes,(259,170),eyes.convert('L').point(lambda i:min(255,4*i)))
        current=((n+18)//20)%len(names)
        label(p,815,497,names[current],32,gold,True)
        for j in range(len(names)):
            x=1050+13*j;p.ellipse((x,511,x+8,519),fill=gold if current==j else '#485b70')
        frames.append(pic.quantize(palette=palette,dither=Image.Dither.NONE))
frames[9].save(D/'beatnik.png')
frames=frames[9:]+frames[:9]
frames[0].save(D/'beatnik.gif',save_all=True,append_images=frames[1:],duration=60,loop=0,disposal=1,optimize=False)

board=Image.new('RGB',(1440,882),ink);d=ImageDraw.Draw(board)
label(d,70,50,'BEATNIK    /    SPI',27,gold,True);label(d,70,106,'Zapojení displeje',53,cream,True)
label(d,902,117,'Bez napájení při zapojování',30,soft)
for left,name,tag in [(68,'GC9A01','1,28″   /   240 × 240'),(922,'ESP32-C3','SuperMini   /   USB-C')]:
    d.rounded_rectangle((left,207,left+450,765),radius=29,fill='#202c40')
    label(d,left+38,239,name,37,'white',True);label(d,left+40,295,tag,25,soft)
for i,(lcd,pin,color,desc) in enumerate([('VCC','3V3','#ff7462','3,3 V'),('GND','GND','#c0ccda','zem'),('SCL  /  SCK','GPIO 4','#ffcb5b','takt SPI'),('SDA  /  MOSI','GPIO 3','#66d5b6','data'),('RES  /  RST','GPIO 0','#d3acff','reset'),('DC  /  RS','GPIO 10','#65c6ff','data / příkaz'),('CS','GPIO 1','#ff97c5','výběr čipu')]):
    y=373+i*57
    label(d,108,y-20,lcd,29,color,True);label(d,959,y-20,pin,29,color,True)
    d.line((467,y,973-30,y),fill=color,width=4)
    for x in [467,943]:d.ellipse((x-7,y-7,x+7,y+7),fill=color)
    d.rounded_rectangle((615,y-21,825,y+21),radius=17,fill=ink);d.text((720,y),desc,font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24),anchor='mm',fill=color)
label(d,70,801,'VCC → 3V3, nikoli 5 V.    •    Schéma signálů, ne fyzické pořadí pinů.',29,cream,True)
board.save(D/'zapojeni.png')

# Rear view, no electronics: show the actual locating arcs versus rails.
guide=Image.new('RGB',(1440,840),'#f4f1e9');d=ImageDraw.Draw(guide)
label(d,62,47,'A, nebo B?',54,ink,True);label(d,62,125,'Pohled do otevřené hlavy zezadu. Rozhoduje tvar desky pod displejem.',30,ink)
d.line((719,225,719,775),fill='#cbc5bb',width=2)
for i,(v,title,size) in enumerate([('A','Kruhová deska','Ø 39,5 mm'),('B','Obdélníková deska','36 × 44,5 mm')]):
    from beatnik import body, guide as rail
    view={'shell':(body,cream,None),'rails':(rail(v=='B'),'#e64523',None)}
    im=shot(180,0,1200,54,view).resize((650,650),Image.Resampling.LANCZOS)
    left=720*i
    guide.paste(im,(left+35,258),im)
    label(d,left+110,205,v+'    /    '+title,34,ink,True)
    label(d,left+254,744,size,31,'#af3020',True)
guide.save(D/'heads.png')