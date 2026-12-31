from PIL import Image,ImageDraw
import glob
f=sorted(glob.glob('views/v-*.png'));W=Image.new('RGB',(2048,404*((len(f)+3)//4)))
for i,p in enumerate(f):
    x,y=i%4*512,i//4*404;W.paste(Image.open(p).convert('RGB').resize((512,384)),(x,y+20));ImageDraw.Draw(W).text((x+4,y+4),p,fill='white')
W.save('views/sheet3d.png')
