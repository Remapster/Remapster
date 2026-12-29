import glob
from PIL import Image,ImageDraw
W=2000;x=y=h=0;c=Image.new('RGB',(W,9000),'white');d=ImageDraw.Draw(c)
for f in sorted(glob.glob('scratch/c_*.png'),key=lambda f:Image.open(f).height):
    m=Image.open(f).convert('RGB')
    if x+m.width>W:x=0;y+=h+30;h=0
    c.paste(m,(x,y+20));d.text((x+4,y+4),f[10:],fill='red');x+=m.width+10;h=max(h,m.height)
c=c.crop((0,0,W,y+h+30));print(c.size)
c.crop((0,0,W,c.height//2)).save('scratch/s1.png');c.crop((0,c.height//2,W,c.height)).save('scratch/s2.png')
