import re,sys
from PIL import Image,ImageDraw
im=Image.open('views/forest-tex-194-190.5-137-filter-dark-gamma3.png').convert('RGB')
# frame: u208->218px, u320->1689px
k=(1689-218)/112; f=lambda x,y:((x/4-208)*k+218,(y/4-192)*k+54)
d=ImageDraw.Draw(im)
for i,m in enumerate(re.findall(r' d="([^"]+)"',open('views/walls-forest.svg').read())):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m)]
    if m.strip().endswith('Z'):p.append(p[0])
    d.line([f(*q) for q in p],fill=(255,0,220),width=4)
im.crop((50,480,1860,1420)).save('scratch/ov.png')
