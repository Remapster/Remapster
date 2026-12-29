import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import make_valid
def paths(f):
    o={}
    area=None
    for l in open(f):
        m=re.match(r'\s*<g id="([^"]*)"',l)
        if m: area=m[1]
        m=re.search(r'<path id="([^"]*)"',l)
        d=re.search(r' d="([^"]*)"',l)
        if m and d: o[m[1]]=(area,d[1],l)
    return o
def rings(d):
    out=[]
    for s in re.split(r'(?=M)',d):
        n=re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)
        if len(n)>2: out.append([(float(a),float(b)) for a,b in n])
    return out
def poly(d):
    g=Polygon()
    for r in rings(d):
        g=g.symmetric_difference(make_valid(Polygon(r)))
    return g
