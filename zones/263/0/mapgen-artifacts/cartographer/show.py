# plots the contour over the texture: whole-map check
import json,re,sys
from PIL import Image,ImageDraw
c=json.load(open('scratch/c3.json'))
im=Image.open('views/height.forest-500-660-1500-1520-x1.png').convert('RGB').resize((2000,1720))
d=ImageDraw.Draw(im)
for p in c['pieces']:
    if p.get('area_yalm2',p.get('area',99))<9: continue
    for s in re.findall(r'M([^MZ]*)',p['d']):
        q=[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',s)]
        q=[((x-500)*2,(y-660)*2) for x,y in q]
        d.line(q+q[:1],fill=(0,0,255),width=2)
im.save('scratch/show.png')
