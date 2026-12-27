import re
from xml.etree import ElementTree as T
for e in T.parse('drawing.svg').getroot().iter():
    d=e.get('d')
    if not d: continue
    for s in re.findall('M[^M]*',d):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',s)]
        xs,ys=n[::2],n[1::2]
        if e.get('data-layer','').startswith('floor') and 740<min(xs) and max(xs)<880 and 600<min(ys) and max(ys)<712: print(e.get('id'),s)
        if 1140<min(xs) and max(xs)<1185 and 1050<min(ys) and max(ys)<1085: print(e.get('id'),e.get('class'),e.get('data-layer'),s)
