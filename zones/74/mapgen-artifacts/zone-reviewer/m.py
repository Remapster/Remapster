from PIL import Image,ImageDraw
import glob,os
f=sorted(glob.glob('scratch/m[1-7]*.png'))
W=Image.new('RGB',(4*560,((len(f)+3)//4)*440))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB').resize((560,420)); x,y=i%4*560,i//4*440
    W.paste(im,(x,y+20)); ImageDraw.Draw(W).text((x+4,y+4),os.path.basename(p),fill='white')
W.save('scratch/all.png')
