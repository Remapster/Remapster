import json,re,glob
from PIL import Image,ImageDraw
x0,y0,z=448,448,3
im=Image.open('preview/map.png').convert('RGB');k=im.width/2048
im=im.crop([int(v*k) for v in (448,448,1600,1728)]).resize((1152*z,1280*z))
d=ImageDraw.Draw(im)
for i,f in enumerate(json.load(open('stops.geojson'))['features']):
    p=f['properties'];g=f['geometry']['coordinates']
    c=(230,0,0) if p['kind']=='drop' else (0,90,255) if p['beyond']=='ground' else (200,0,220)
    q=[((a-x0)*z,(b-y0)*z) for a,b in g]
    d.line(q,fill=c,width=2);d.text((q[len(q)//2][0]+3,q[len(q)//2][1]),str(i),fill=c)
im.save('scratch/stops_o.png')
for n,b in dict(c=(860,850,1190,1100),d=(860,1090,1190,1340),n=(860,500,1190,850),w=(448,880,860,1200),s=(700,1430,1330,1610)).items():
    im.crop([(b[0]-x0)*z,(b[1]-y0)*z,(b[2]-x0)*z,(b[3]-y0)*z]).save(f'scratch/st_{n}.png')
