import re
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
def load():
    s=open('drawing.svg').read(); i=s.index('id="parradamo-tor"'); j=s.index('id="chasm"')
    P={}
    for m in re.finditer(r'<path id="(floor-\d+)"[^>]* d="([^"]*)"',s[i:j]):
        rings=[]
        for sub in re.split(r'(?=M)',m[2]):
            p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
            if len(p)>2: rings.append(Polygon(p).buffer(0))
        g=rings[0]
        for r in rings[1:]: g=g.symmetric_difference(r)
        P[m[1]]=g
    return P
def all_floor():
    s=open('drawing.svg').read(); L=[]
    for t in re.findall(r'<path [^>]*>',s):
        if 'data-layer="floor' not in t: continue
        d=re.search(r' d="([^"]*)"',t)[1]; g=None
        for sub in re.split(r'(?=M)',d):
            p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
            if len(p)>2:
                r=Polygon(p).buffer(0); g=r if g is None else g.symmetric_difference(r)
        L.append((re.search(r'id="([^"]*)"',t)[1],g))
    return L
