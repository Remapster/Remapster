# texture tiles + walkable outline + drawing walls, block by block
import sys,json,re
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
x0,y0,x1,y1,z=map(int,sys.argv[1:6])
out=Image.new('RGB',((x1-x0)*z,(y1-y0)*z))
for t in json.load(open('texturemap.field.json'))['tiles']:
    a,b=t['x']/16,t['y']/16; r=512
    X0,Y0,X1,Y1=max(x0,a),max(y0,b),min(x1,a+r),min(y1,b+r)
    if X0>=X1 or Y0>=Y1: continue
    im=Image.open(t['file']).convert('RGB').crop([int(v*16) for v in (X0-a,Y0-b,X1-a,Y1-b)]).resize((int((X1-X0)*z),int((Y1-Y0)*z)),Image.LANCZOS)
    out.paste(im,(int((X0-x0)*z),int((Y0-y0)*z)))
plain=out.copy(); d=ImageDraw.Draw(out)
g=json.load(open('walkable.geojson'))
s=1
def P(c): return [((u*s-x0)*z,(v*s-y0)*z) for u,v,*_ in c]
for f in g['features']:
    gm=f['geometry']
    ps=gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']] if gm['type']=='Polygon' else []
    for p in ps:
        for r in p: d.line(P(r),fill=(0,170,255),width=2)
for m in re.finditer(r'<path[^>]*data-layer="walls" d="([^"]*)"',open('drawing.svg').read()):
    pts=re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[1]); q=[((float(a)-x0)*z,(float(b)-y0)*z) for a,b in pts]
    if m[1].strip().endswith('Z'): q.append(q[0])
    d.line(q,fill=(255,0,0),width=2)
w=Image.new('RGB',(out.width*2+10,out.height)); w.paste(plain,(0,0)); w.paste(out,(out.width+10,0)); w.save(sys.argv[6])
