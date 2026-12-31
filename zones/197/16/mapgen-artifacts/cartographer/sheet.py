from PIL import Image,ImageDraw
import glob
f=sorted(glob.glob('views/top_*.png')); W=Image.new('RGB',(5*400,3*420))
for i,p in enumerate(f):
    x,y=i%5*400,i//5*420; W.paste(Image.open(p).convert('RGB').resize((400,400)),(x,y+20)); ImageDraw.Draw(W).text((x+4,y+4),p,fill='white')
W.save('views/top.png')
