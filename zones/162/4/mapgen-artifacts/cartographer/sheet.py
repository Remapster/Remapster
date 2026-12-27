import sys,glob,os
from PIL import Image,ImageDraw
f=sys.argv[2:];n=3
S=Image.new('RGB',(480*n,380*((len(f)+n-1)//n)))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB').resize((480,360)).point(lambda v:min(255,int((v/255)**.6*255)))
    S.paste(im,(480*(i%n),380*(i//n)+20));ImageDraw.Draw(S).text((480*(i%n)+4,380*(i//n)+4),os.path.basename(p),fill='white')
S.save(sys.argv[1])
