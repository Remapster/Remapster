import subprocess,re,json,sys
from lxml import etree
from shapely.geometry import Polygon,LineString
from shapely import union_all
t=etree.parse('out/drawing.svg');d=[e for e in t.iter('{*}path') if e.get('id')=='floor-1'][0].get('d')
rs=[[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',s)] for s in d.split('Z') if s.strip()]
P=Polygon(rs[0],rs[1:]).buffer(-6)
o=subprocess.run(['./mgpy','measure.py','drops','440','460','1660','1860','--trim','all','--drawing'],capture_output=True,text=True).stdout
n=0
for l in o.splitlines():
    m=re.match(r'\s+([\d.]+) yalm down.*?([\d.]+) long\s+\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m:
        a=list(map(float,m.groups()));L=LineString([a[2:4],a[4:6]])
        if P.contains(L) and a[1]>9 and a[0]>1.5:print(l[:140]);n+=1
print(n)
