import re
from PIL import Image,ImageDraw
im=Image.new('RGB',(1400,900),'white');d=ImageDraw.Draw(im)
for i in range(1,5):
  ox=((i-1)%2)*700;oy=((i-1)//2)*450
  d.text((ox+5,oy+5),str(i),fill='black')
  for m in re.findall(r' d="([^"]+)"',open(f'scratch/w{i}.svg').read()):
    p=[((float(x)-1335)*4.6+ox,(float(y)-1590)*4.6+oy+20) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m)]
    if 'Z' in m.upper(): p.append(p[0])
    d.line(p,fill='purple',width=3)
im.save('scratch/w.png')
