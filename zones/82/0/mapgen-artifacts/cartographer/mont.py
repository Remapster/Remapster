import sys
from PIL import Image, ImageDraw
out,*n=sys.argv[1:]
W,H=640,427
r=(len(n)+1)//2
m=Image.new('RGB',(W*2,H*r))
for i,x in enumerate(n):
    im=Image.open(f'views/v-{x}.png').convert('RGB').resize((W,H)); ImageDraw.Draw(im).text((8,8),x,fill=(255,255,0))
    m.paste(im,(i%2*W,i//2*H))
m.save(out)
