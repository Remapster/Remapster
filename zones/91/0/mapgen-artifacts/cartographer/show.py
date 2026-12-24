import json,re
from PIL import Image,ImageDraw
L=json.load(open('scratch/ledges.json'))
im=Image.open('views/texture.field-64-64-1984-1984-x1.png').convert('RGB')
def crop(x0,y0,x1,y1,z,out):
    c=im.crop((x0-64,y0-64,x1-64,y1-64)).resize(((x1-x0)*z,(y1-y0)*z)); d=ImageDraw.Draw(c)
    for k,v in L.items():
        q=[((x-x0+.5)*z,(y-y0+.5)*z) for x,y in v['pts']]
        for i in range(len(q)-1): d.line([q[i],q[i+1]],fill=(255,40,40) if v['blocked'][i] else (255,200,0),width=2)
        for i in range(0,len(q),20): d.text(q[i],k+str(i),fill=(255,255,255))
    c.save(out)
crop(480,960,1300,1660,2,'scratch/show.png')
