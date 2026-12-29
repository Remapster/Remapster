import sys; sys.path.insert(0,'scratch')
from geo import *
from shapely.geometry import LineString
D=paths('drawing.svg'); C=paths('out/decor.svg')
def lines(d):
    o=[]
    for s in re.split(r'(?=M)',d):
        n=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)]
        if len(n)>1:
            if 'Z' in s: n.append(n[0])
            o.append(LineString(n))
    return o
print({re.search('class="([^"]*)"',v[2])[1] for k,v in D.items()})
wl=unary_union([l for k,v in D.items() if not k.startswith('floor-') for l in lines(v[1])])
fl=poly(D['floor-100'][1]); w=poly(C['ways-west'][1])
for r in (1,1.3,1.5,1.7,2): print(r, fl.difference(wl.buffer(r)).symmetric_difference(w).area)
print('walls without id floor:',len(D))
# faces/lines vs floor
F={k:poly(v[1]) for k,v in D.items() if k.startswith('floor-')}
tor=unary_union([F[k] for k in F if D[k][0]=='parradamo-tor'])
cl=unary_union([poly(C[k][1]) for k in C if re.match(r'cliff-\d',k)])
fc=poly(C['cliff-faces'][1])
print('ground bdry->tor gap', F['floor-200'].distance(tor))
import numpy as np
for k in sorted(C):
    if k.startswith('cliff'):
        g=poly(C[k][1]); print(k,[round(x) for x in g.bounds],round(g.area,1),'on tor',round(g.intersection(tor).area,1),'on faces',round(g.intersection(fc).area,1),'on ground',round(g.intersection(F['floor-200']).area,1), 'width~',round(2*g.area/g.length,2))
print(D['floor-301'][1][:300]); print(C['cliff-1'][1][:500])
