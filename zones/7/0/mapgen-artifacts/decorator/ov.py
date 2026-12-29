import sys,re; sys.path.insert(0,'scratch')
from tor import *; from gaps import ink,poly
I=ink(); s=open('out/decor.svg').read(); G=lambda i: poly(re.search(rf'<path id="{i}"[^>]* d="([^"]*)"',s)[1])
W=unary_union([G('ways-west'),G('ways-east')]); F=dict(all_floor()); fl=unary_union([F['floor-100'],F['floor-200']]); T=unary_union(list(load().values()))
print('wash on ink',round(W.intersection(I).area),'of ink',round(I.area),'| ground bare',round(fl.difference(W).difference(I).difference(T).area,1),'| wash on Tor floor',round(W.intersection(T).area,2),'| on cliffs',round(W.intersection(G('cliff-faces')).area,2))
print('wash depth into ink: left after shrinking ink .4 px',round(W.intersection(I.buffer(-.4)).area,2))
import json
g=[poly(m) for m in re.findall(r'<path id="gas-\d+"[^>]* d="([^"]*)"',s)]; print(len(g),'gas marks')
from gaps import P
from shapely.geometry import Point
print('largest distance of a mark from its remark spot',max(min(q.centroid.distance(Point(p)) for q in g) for p in P))
