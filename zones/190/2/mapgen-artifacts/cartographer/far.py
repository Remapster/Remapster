import re
from lxml import etree
from shapely.geometry import LineString
from shapely.ops import unary_union
L=[]
for e in etree.parse('out/drawing.svg').iter():
    if e.get('points'):
        n=list(map(float,re.findall(r'[\d.]+',e.get('points'))));L.append(LineString(list(zip(n[::2],n[1::2]))))
U=unary_union(L)
for l in open('scratch/drops.txt'):
    m=re.search(r'\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m:
        a=list(map(int,m.groups())); d=LineString([a[:2],a[2:]]).interpolate(.5,normalized=True).distance(U)
        if d>5: print(round(d),l.strip())
