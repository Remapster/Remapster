from PIL import Image,ImageDraw
import glob,sys
f=sys.argv[2:]; W=700;H=525
im=Image.new('RGB',(W*3,H*((len(f)+2)//3)))
for i,p in enumerate(f):
    a=Image.open(p).convert('RGB').resize((W,H)); ImageDraw.Draw(a).text((5,5),p[6:],fill=(255,0,0)); im.paste(a,(i%3*W,i//3*H))
im.save(sys.argv[1])
