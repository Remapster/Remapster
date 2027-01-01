import sys
from PIL import Image, ImageDraw
out,*n=sys.argv[1:]
S=Image.new('RGB',(4*480,((len(n)+3)//4)*360))
for i,k in enumerate(n):
    im=Image.open(f'scratch/v/{k}.png').convert('RGB').resize((480,360)); ImageDraw.Draw(im).text((5,5),k,fill=(255,0,0))
    S.paste(im,(i%4*480,i//4*360))
S.save(out)
