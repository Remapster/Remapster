# walkable floor of the west half, coloured by height, two pictures: lower and upper pieces
import json
from PIL import Image, ImageDraw
d=json.load(open('walkable.geojson'))
def col(h):
    t=max(0,min(1,(h+5)/33)); import colorsys
    r,g,b=colorsys.hsv_to_rgb(0.7*(1-t),0.7,0.95); return (int(r*255),int(g*255),int(b*255),255)
for lv in (0,1,2):
    im=Image.new('RGBA',(1040,1000),'white'); dr=ImageDraw.Draw(im)
    fs=[f for f in d['features'] if f['properties']['level']==lv]
    fs.sort(key=lambda f:f['properties']['h'][0])
    for f in fs:
        g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        h=sum(f['properties']['h'])/2
        for p in ps:
            m=Image.new('L',im.size,0); md=ImageDraw.Draw(m)
            for i,r in enumerate(p): md.polygon([(x-20,y-480) for x,y in r],fill=0 if i else 255)
            im.paste(col(h),(0,0),m)
            for r in p: dr.line([(x-20,y-480) for x,y in r],fill='black')
            x0=min(q[0] for q in p[0]);x1=max(q[0] for q in p[0]);y0=min(q[1] for q in p[0]);y1=max(q[1] for q in p[0])
            if (x1-x0)*(y1-y0)>900: dr.text(((x0+x1)/2-30,(y0+y1)/2-485),'%s:%g..%g'%(f['properties'].get('piece','r'),*f['properties']['h']),fill='red')
    im.convert('RGB').save('scratch/walk%d.png'%lv)
