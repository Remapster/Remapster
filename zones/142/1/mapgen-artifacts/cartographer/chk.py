import re
from shapely.geometry import Polygon
for i,d in re.findall(r'id="(floor-\d+)"[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    r=[[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',q)] for q in d.split('Z') if q.strip()]
    p=Polygon(r[0],r[1:]);print(i,p.is_valid,p.area)
