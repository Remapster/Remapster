import re,sys
from xml.etree import ElementTree as T
from shapely.geometry import LineString,Point
from shapely.ops import polygonize,unary_union
r=T.parse('drawing.svg').getroot()
L=[]
for e in r.iter():
    d=e.get('d'); c=e.get('class') or ''
    if not d or 'rm-s-' not in c: continue
    if re.search('[a-zA-KN-Y]',d.replace('Z','')): print('odd',e.get('id'),d[:80])
    for s in re.findall('M[^M]*',d):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',s)]
        p=list(zip(n[::2],n[1::2]))
        if 'Z' in s:p.append(p[0])
        if len(p)>1:L.append(LineString(p))
F=list(polygonize(unary_union(L)))
for x,y in eval(sys.argv[1]):
    m=[f for f in F if f.contains(Point(x,y))]
    print((x,y),len(m)); 
    for f in m: print(round(f.area),f.bounds,'M'+' L'.join('%g,%g'%q for q in list(f.exterior.coords)[:-1])+' Z', len(f.interiors))
