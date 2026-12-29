import glob
from PIL import Image,ImageDraw
f=sorted(glob.glob('views/view_*.png'));W,H=640,480
s=Image.new('RGB',(W*3,H*4))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB').resize((W,H));ImageDraw.Draw(im).text((5,5),p,fill=(255,0,0));s.paste(im,(i%3*W,i//3*H))
s.save('views/all.png')
