import json,statistics as st
g={(int(a),int(b)):(f,s) for a,b,f,s in json.load(open('scratch/grid.json'))}
def F(p):
    f=g[p][0]
    return min(f) if f else None
def R(p):
    f0=F(p); s=[h for h,_ in g[p][1] if h>f0+3]
    return min(s)-f0 if s else 99
for n,fn in(('FLOOR',lambda p:-F(p)),('HEADROOM',R)):
  for a,b in((162,250),(250,336)):
    print(n);print('    '+''.join('%3d'%(u%100) for u in range(a,b,2)))
    for v in range(186,311,2):
        if any(g[u,v][0] for u in range(a,b,2)): print('%3d '%v+''.join('%3s'%(round(fn((u,v))) if g[u,v][0] else '.') for u in range(a,b,2)))
