import re,json
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon,Point
ids=[*range(8,14),*range(32,38),*range(80,86),*range(104,110),*range(152,158),*range(176,182),*range(227,233),*range(251,257),348,349,362,363,*range(390,394),*range(414,418)]
d={e.get('id'):e for e in ET.parse('drawing.svg').iter() if e.get('id')}
dec=[e for e in ET.parse('decor.svg').iter() if (e.get('id') or '').startswith('pond')]
m={e.get('id'):e for e in ET.parse('map.svg').iter() if e.get('id')}
def poly(e):
    s=e.get('d') or e.get('points'); n=list(map(float,re.findall(r'-?\d+\.?\d*',s))); return Polygon(list(zip(n[::2],n[1::2])))
print(len(ids),len(dec),{e.get('class') for e in dec},[k for k in (e.get('id') for e in dec) if k not in m])
print('d example',dec[0].attrib,d['wall-8'].attrib)
P=[(e.get('id'),poly(e)) for e in dec]
for i in ids:
    w=d.get(f'wall-{i}')
    if w is None: print('gone',i);continue
    p=poly(w); q=max(P,key=lambda t:t[1].buffer(0).intersection(p.buffer(0)).area)
    s=p.buffer(0).symmetric_difference(q[1].buffer(0)).area
    if s>1 or w.get('data-pit') or w.get('data-hole'): print(i,q[0],s,w.attrib)
print('pit/hole in map',sum(1 for e in m.values() if 'pit' in (e.get('class') or '') or 'pit' in (e.get('id') or '') or e.get('data-pit') or e.get('data-hole')))
