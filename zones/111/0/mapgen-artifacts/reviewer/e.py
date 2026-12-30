import re,sys,subprocess
import xml.etree.ElementTree as E
from shapely.geometry import LineString,Point
L=[]
for e in E.parse('drawing.svg').iter():
    if e.get('d') and 'floor' not in e.get('id',''):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',e.get('d'))]
        L.append(LineString(list(zip(n[::2],n[1::2]))))
T=[(752,912),(1104,912),(1008,1072),(880,1200),(1232,1040),(1072,1296)]
c={}
for l in sys.stdin:
    m=re.search(r'([\d.]+) yalm down.*?\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if not m or 'just off' in l or 'line' in l.split('L0')[-1]: continue
    h,*v=map(float,m.groups()); p=Point((v[0]+v[2])/2,(v[1]+v[3])/2)
    if min(p.distance(Point(t)) for t in T)<36: k='tower'
    else:
        d=min(p.distance(x) for x in L); k='<=6' if d<=6 else 'FAR'
        if k=='FAR': print(h,v,round(d,1))
    c[k]=c.get(k,0)+1
print(c)
