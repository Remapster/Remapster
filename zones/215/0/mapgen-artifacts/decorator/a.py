import sys; sys.path.insert(0,'scratch')
from geo import *
D=paths('drawing.svg'); C=paths('out/decor.svg')
for k,v in D.items():
    if v[0]=='parradamo-tor': p=poly(v[1]); print(k,re.search(r'class="[^"]*"',v[2])[0],re.search(r'data-layer="[^"]*"',v[2])[0],[round(x,2) for x in p.bounds],round(p.area,1),len(v[1]))
F={k:poly(v[1]) for k,v in D.items() if k.startswith('floor-')}
tor=unary_union([F[k] for k in F if D[k][0]=='parradamo-tor'])
G=F['floor-200']
print('tor',tor.area,'overlap ground',tor.intersection(G).area)
faces=poly(C['cliff-faces'][1]); W=poly(C['ways-east'][1])
print('faces on tor',faces.intersection(tor).area,'faces on ground',faces.intersection(G).area,'ways on tor',W.intersection(tor).area,'ways on faces',W.intersection(faces).area)
hull=tor.convex_hull.buffer(2)
gap=hull.difference(tor).difference(faces).difference(W)
print('gap');[print([round(x,1) for x in p.bounds],round(p.area,2)) for p in sorted(gap.geoms,key=lambda p:-p.area)[:15]]
for k in C:
    if k.startswith('cliff'): p=poly(C[k][1]); print(k,p.area,len(C[k][1]),len(rings(C[k][1])))
