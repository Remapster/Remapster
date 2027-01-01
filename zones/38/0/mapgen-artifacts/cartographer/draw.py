import json,re
j=json.load(open('scratch/rim.json'))
def find(o):
    if isinstance(o,dict):
        if isinstance(o.get('d'),str): yield o['d']
        for v in o.values(): yield from find(v)
    elif isinstance(o,list):
        for v in o: yield from find(v)
ds=list(find(j)); assert len(ds)==1,ds
d=ds[0]; P=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
print(len(P),d)
import math
def near(q):
    b=1e9
    for a,c in zip(P,P[1:]+P[:1]):
        dx,dy=c[0]-a[0],c[1]-a[1]; t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/(dx*dx+dy*dy)))
        b=min(b,math.dist(q,(a[0]+t*dx,a[1]+t*dy)))
    return b
v=[near(p) for f in json.load(open('stops.geojson'))['features'] for p in f['geometry']['coordinates']]
print('unseen wall to rim px: min %.0f median %.0f max %.0f n %d'%(min(v),sorted(v)[len(v)//2],max(v),len(v)))
print({f['properties']['kind'] for f in json.load(open('stops.geojson'))['features']})
s=open('out/drawing.svg').read()
g=f'''<g id="island" data-name="Island">
<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" d="{d}"/>
<path id="wall-1" data-layer="walls" class="rm-s-wall" d="{d}"/>
</g>
<g id="ruin-north-west" data-name="North-west ruin">
<path id="floor-2" data-layer="floor-L0" class="rm-f-floor_built" d="M788,704 L892,704 L892,808 L788,808 Z"/>
<line id="wall-2" data-layer="walls" class="rm-s-wall_built" x1="814" y1="729" x2="790" y2="705"/>
<line id="wall-3" data-layer="walls" class="rm-s-wall_built" x1="866" y1="729" x2="890" y2="705"/>
<line id="wall-4" data-layer="walls" class="rm-s-wall_built" x1="814" y1="783" x2="790" y2="807"/>
<line id="wall-5" data-layer="walls" class="rm-s-wall_built" x1="866" y1="783" x2="890" y2="807"/>
</g>
<g id="ruin-south-east" data-name="South-east ruin">
<path id="floor-3" data-layer="floor-L0" class="rm-f-floor_built" d="M1155,1070 L1294,1070 L1294,1210 L1155,1210 Z"/>
</g>
</svg>'''
assert '<g id=' not in s
open('out/drawing.svg','w').write(s.replace('</svg>',g))
