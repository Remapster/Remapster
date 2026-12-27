import re
from PIL import Image,ImageDraw
im=Image.open('views/halls-tex-205-139-118.png').convert('RGB'); d=ImageDraw.Draw(im)
s=open('views/walls-all.svg').read()
k=(1398-69)/(320-208)
f=lambda x,y:(69+(x/4-208)*k,93.5+(y/4-144)*k)
for p in re.findall(r' d="([^"]+)"',s):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',p)]
    if 'Z' in p: pts.append(pts[0])
    d.line([f(*q) for q in pts],fill=(255,40,200),width=3)
im.crop((60,290,1434,1200)).save('views/ov.png')
