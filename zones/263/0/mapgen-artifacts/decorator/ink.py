# slivers and hidden ink, in px, from the composed wall
import re
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
m=open('preview/map.svg').read()
print(re.findall(r'<g id="(?:buildings.gen.landmarks|walls.gen.L0|walls)"[^>]*>',m))
w=re.search(r'<path id="wall-1" class="rm-f-ink" d="([^"]*)"',m)[1]
rings=[[(float(a)*4,float(b)*4) for a,b in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',r)] for r in w.split('M') if r.strip()]
ink=unary_union([Polygon(r).buffer(0) for r in rings if len(r)>3])
s=open('out/decor.svg').read()
d=re.search(r'id="arena-roots" [^>]*? d="M(.*?) L632,1171 ',s)[1]
e=[tuple(map(float,p.split(','))) for p in d.split(' L')]
band=Polygon(e+[(625,1140)])
win=box(588,1112,660,1159).union(box(588,1112,634,1184))
line=[(656,1160),(656,1133),(650,1120),(635,1116),(608,1117),(597,1121),(592,1132),(592,1164),(599,1177),(610,1179),(636,1179)]
room=Polygon(line+[(625,1140)])
print('ink area hidden',round(ink.intersection(band).intersection(win).area,1),'of',round(ink.intersection(win).area,1),' sliver',round(room.difference(band).difference(ink.buffer(.02)).intersection(win).area,2))
