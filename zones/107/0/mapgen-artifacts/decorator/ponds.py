import re
from shapely.geometry import Polygon, Point
s=open('drawing.svg').read(); p='out/decor.svg'; o=open(p).read()
pts=[(687,977),(627,1007),(653,1035),(594,1040),(619,1044),(641,1057),(625,1063),(655,1082),(639,1087),(721,1011),(661,1101),(685,1105),(628,1108),(623,1136)]
L=[];un=set(pts)
for n in (21,24,25,27,30,32,35,36,39,40,42,45,46,49):
    e=re.search(r'<path id="wall-%d"[^>]*>'%n,s).group(0); d=re.search(r' d="([^"]*)"',e).group(1)
    P=Polygon([tuple(map(float,a.split(','))) for a in re.findall(r'[\d.]+,[\d.]+',d)])
    hit=[q for q in pts if P.contains(Point(q))]; un-=set(hit)
    print(n,d.count('M'),d.strip()[-1],round(P.area),P.is_valid,hit,'pit' if 'data-pit' in e else '',e[:120])
    if d.strip()[-1]!='Z': d+=' Z'
    L.append(f'<path id="water.fumarole-{len(L)+1}" data-layer="water" class="rm-f-pond" d="{d}"/>')
print('unmatched',un)
g='<g id="the-fumaroles" data-name="The Fumaroles">\n'
assert g in o and 'water.fumarole-' not in o
open(p,'w').write(o.replace(g,g+'\n'.join(L)+'\n'))
