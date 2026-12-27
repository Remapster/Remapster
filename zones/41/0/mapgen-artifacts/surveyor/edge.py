import json
g=json.load(open('walkable.geojson'))
c=g['features'][0]['geometry'];P=c['coordinates'] if c['type']=='MultiPolygon' else [c['coordinates']]
pts=[p for poly in P for r in poly for p in r]
for n,(a,b,c2,d) in {'gate':(196,186,206,198),'nw':(140,168,146,175),'se':(281,341,288,347)}.items():
    q=[(round(x,2),round(y,2)) for x,y,*_ in pts if a<=x<=c2 and b<=y<=d]
    print(n,len(q),'minx',min(q),'maxy',max(q,key=lambda t:t[1]),sorted(q)[:40:2] if n!='se' else sorted(q,key=lambda t:-t[1])[:24:2])
from pathlib import Path
