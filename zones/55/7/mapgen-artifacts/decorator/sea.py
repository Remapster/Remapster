import re,sys
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely import set_precision
r=ET.parse('drawing.svg').getroot()
fl=[];wl=[];rocks=[]
def subs(d):
    for s in re.split('M',d)[1:]:
        yield [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)], 'Z' in s
for g in r:
    for e in g:
        d=None if e.get('id') in('floor-13','floor-14','floor-15') else e.get('d')
        if not d: continue
        if e.get('data-layer') in('floor-L0','context'):
            p=None
            for pts,_ in subs(d):
                q=Polygon(pts).buffer(0); p=q if p is None else p.symmetric_difference(q)
            fl.append(p)
        else:
            for pts,z in subs(d):
                if z: rocks.append(Polygon(pts).buffer(0))
                wl.append(LineString(pts+([pts[0]] if z else [])))
coast=[(1383,879),(1386,886),(1384,897),(1381,907),(1373,910),(1364,918),(1359,926)]
close=[LineString([(580,1279),(0,1279)]),LineString([(1359,926),(1376,985),(1430,1050),(1560,1130),(2048,1300)]),LineString(coast)]
solid=unary_union(fl+rocks+[l.buffer(.6) for l in wl+close])
free=box(0,0,2048,2048).difference(solid)
seeds=[(1100,1400),(850,1040),(1190,920),(1322,765),(1320,860),(1060,960),(1385,890),(840,1110),(890,1180)]
fs=[f for f in free.geoms if any(f.contains(Point(s)) for s in seeds)]
for f in free.geoms: print(round(f.area),f.representative_point().coords[0],f in fs)
sea=unary_union([f.buffer(1.2,join_style=2) for f in fs]).intersection(box(0,0,2048,2048)).simplify(1)
for q in (getattr(sea,'geoms',None) or [sea]): print('part',q.bounds,len(q.interiors))
def ring(c): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(c)[:-1])+' Z'
d=' '.join(ring(c.coords) for q in (getattr(sea,'geoms',None) or [sea]) for c in [q.exterior,*q.interiors])
open('scratch/sea.txt','w').write(d)
import subprocess
s=open('out/decor.svg').read()
s=re.sub(r'<path id="(water\.sea|coast\.east)"[^>]*/>\n','',s)
s=s.replace('<g id="west-shore" data-name="West shore">\n','<g id="west-shore" data-name="West shore">\n<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="'+d+'"/>\n')
s=s.replace('<g id="north-east-shore" data-name="North east shore">\n','<g id="north-east-shore" data-name="North east shore">\n<path id="coast.east" data-layer="decorations" class="rm-s-decoration" d="M'+' L'.join(f'{x},{y}' for x,y in coast)+'"/>\n')
open('out/decor.svg','w').write(s)
