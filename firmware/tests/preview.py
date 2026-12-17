from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

src = Path('eyes.raw').read_bytes()
assert len(src) == 20 * 240 * 240 * 3
out = Image.new('RGB', (1120, 1760), '#141924')
d = ImageDraw.Draw(out)
font = ImageFont.load_default(size=23)
mask = Image.new('L', (240,240))
ImageDraw.Draw(mask).ellipse((0,0,239,239), fill=255)
for i, title in enumerate(['CHILL', 'HAPPY', 'CURIOUS', 'FOCUS', 'SLEEP', 'PLAYFUL', 'SURPRISE', 'HEARTS', 'SPARK', 'CAT', 'SAD', 'ANGRY', 'DIZZY', 'ROBOT', 'SHY', 'SUSPICIOUS', 'LAUGH', 'MUSIC', 'FROST', 'PIRATE']):
    start = i * 240 * 240 * 3
    img = Image.frombytes('RGB', (240,240), src[start:start+240*240*3])
    x = 20 + (i % 4) * 280
    y = (i // 4) * 352
    out.paste(img, (x,y+24), mask)
    d.text((x+120,y+302), title, anchor='mm', fill='#fff0d4', font=font)
out.save('eyes.png')