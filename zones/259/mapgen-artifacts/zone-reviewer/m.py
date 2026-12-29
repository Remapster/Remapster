import glob
from PIL import Image,ImageDraw
fs=[]
for i in range(1,16):
    for f in sorted(glob.glob(f'maps/{i}/views/map-*-x4.png')): fs.append((i,f))
ims=[(i,Image.open(f).convert('RGB')) for i,f in fs]
W=2400;x=y=h=0;c=Image.new('RGB',(W,3400),'white');d=ImageDraw.Draw(c)
for i,m in ims:
    if m.height>900 or m.width>2000: continue
    if x+m.width>W: x=0;y+=h+30;h=0
    c.paste(m,(x,y+24));d.text((x+4,y+4),f'map {i}',fill='red');x+=m.width+10;h=max(h,m.height)
c.crop((0,0,W,y+h+30)).save('scratch/gates.png')
