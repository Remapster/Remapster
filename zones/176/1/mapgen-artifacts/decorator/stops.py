import json,re,sys
from PIL import Image,ImageDraw
x0,y0,x1,y1,z=map(int,sys.argv[1:6])
im=Image.new('RGB',((x1-x0)*z,(y1-y0)*z),'white');d=ImageDraw.Draw(im)
def polys(g):
    c=g['coordinates'];t=g['type']
    return {'Polygon':[c],'MultiPolygon':c}.get(t,[])
T=lambda p:((p[0]-x0)*z,(p[1]-y0)*z)
for fn,col,hole in(('walkable.geojson','#f3c9c9','white'),('reachable.geojson','#bfe3bf','white')):
    for f in json.load(open(fn))['features']:
        for r in polys(f['geometry']):
            d.polygon([T(p) for p in r[0]],fill=col)
            for h in r[1:]: d.polygon([T(p) for p in h],fill=hole)
for m in re.finditer(r'<path id="([^"]*)"[^>]*? d="([^"]+)"',open('drawing.svg').read()):
    if not re.match('wall|ledge',m[1]):continue
    for s in m[2].split('M')[1:]:
        n=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s)]
        if len(n)>1:d.line([T(p) for p in n],fill='brown' if 'ledge' in m[1] else 'black',width=2)
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry'];p=f['properties'];c=g['coordinates']
    for l in (c if g['type'].startswith('Multi') else [c]):
        d.line([T(q) for q in l],fill='blue' if p['kind']=='unseen' else 'red',width=4)
        d.text(T(l[len(l)//2]),str(p['h']),fill='black')
im.save(sys.argv[6])
