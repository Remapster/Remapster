import re
from PIL import Image,ImageDraw
W=(820,820,1440,1230);k=2
im=Image.new('RGB',((W[2]-W[0])*k,(W[3]-W[1])*k),'white');d=ImageDraw.Draw(im)
for l in open('views/walls-hall.svg'):
  m=re.search(r' d="([^"]+)"',l)
  if not m: continue
  h=float(re.search(r'data-h="([^"]+)',l).group(1))
  p=[((float(a)-W[0])*k,(float(b)-W[1])*k) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m.group(1))]
  d.line(p,fill='blue' if h<-5 else 'red' if h<5 else 'green',width=2)
im.save('scratch/walls.png')
