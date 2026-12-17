from PIL import Image,ImageDraw
frames=[]
with open('moods.raw','rb') as src:
    for i in range(60):
        pic=Image.new('RGB',(780,520),'#141924')
        mask=Image.new('L',(240,240))
        ImageDraw.Draw(mask).ellipse((0,0,239,239),fill=255)
        for j in range(6):
            eye=Image.frombytes('RGB',(240,240),src.read(240*240*3))
            pic.paste(eye,(10+260*(j%3),10+260*(j//3)),mask)
        frames.append(pic)
frames[0].save('moods.gif',save_all=True,append_images=frames[1:],duration=50,loop=0)
