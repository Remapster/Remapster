import subprocess,json
from shapely import wkt
from shapely.geometry import Polygon
import re
F=[]
t=subprocess.run(['./mgpy','svgq.py','list','--points'],capture_output=True,text=True).stdout.split('drawing.svg: ')
for b in t:
    if re.match(r'floor-(1|2|3|34|35|36|38)  ',b):
        l=b.split('\n')[1].strip()
        F.append(Polygon([tuple(map(float,p.split(','))) for p in l.split()]).buffer(0))
