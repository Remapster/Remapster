import json,re
from PIL import Image,ImageDraw,ImageChops,ImageFilter
import numpy as np
S=3;X0,Y0,X1,Y1=704,704,1344,1344
def new(): return Image.new('1',((X1-X0)*S,(Y1-Y0)*S))
def T(r): return [((x-X0)*S,(y-Y0)*S) for x,y in r]
R=new();d=ImageDraw.Draw(R)
for f in json.load(open('reachable.geojson'))['features']:
    g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for q in ps:
        t=new();e=ImageDraw.Draw(t);e.polygon(T(q[0]),fill=1)
        for h in q[1:]:e.polygon(T(h),fill=0)
        R=ImageChops.logical_or(R,t)
D=new()
for l in open('out/drawing.svg'):
    if 'id="floor-' in l and 'data-unreached' not in l and 'floor-15' not in l:
        t=new();e=ImageDraw.Draw(t)
        for i,s in enumerate(re.search(r' d="([^"]*)"',l).group(1).split('M')[1:]):
            p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)];e.polygon(T(p),fill=0 if i else 1)
        D=ImageChops.logical_or(D,t)
r=np.array(R);dd=np.array(D)
o=np.zeros(r.shape+(3,),np.uint8)+240
o[r&dd]=(190,220,190);o[r&~dd]=(40,90,230);o[dd&~r]=(230,60,40)
im=Image.fromarray(o);e=ImageDraw.Draw(im)
for v in range(720,1344,40):
    e.line(T([(v,Y0),(v,Y1)]),fill=(170,170,170));e.line(T([(X0,v),(X1,v)]),fill=(170,170,170));e.text(T([(v,Y0)])[0],str(v),fill=0);e.text(T([(X0,v)])[0],str(v),fill=0)
im.save('views/cmp.png')
