import sys; sys.path.insert(0,'scratch')
from geo import *
D=paths('drawing.svg'); C=paths('out/decor.svg')
print('commands in d:',{k:set(re.findall('[A-Za-z]',D[k][1])) for k in ('floor-100','floor-200','floor-301')}, set(re.findall('[A-Za-z]',C['ways-east'][1])))
F={k:poly(v[1]) for k,v in D.items() if k.startswith('floor-')}
W={k:poly(v[1]) for k,v in C.items()}
tor=unary_union([F[k] for k in F if D[k][0]=='parradamo-tor'])
for a,b in (('ways-west','floor-100'),('ways-east','floor-200')):
    print(a,W[a].area,b,F[b].area)
    for n,g in (('ways off floor',W[a].difference(F[b])),('floor without ways',F[b].difference(W[a]).buffer(-1.0).buffer(1.0))):
        ps=[p for p in getattr(g,'geoms',[g]) if p.area>1.5]
        print(n,round(g.area,1)); [print('   ',[round(x) for x in p.bounds],round(p.area,1)) for p in sorted(ps,key=lambda p:-p.area)[:25]]
cl=unary_union([W[k] for k in W if re.match(r'cliff-\d',k)])
print('ways-east over tor',W['ways-east'].intersection(tor).area)
print('tor floor',tor.area,'faces',W['cliff-faces'].area,'faces on tor floor',W['cliff-faces'].intersection(tor).area,'lines',cl.area,'faces bounds',W['cliff-faces'].bounds)
g=W['cliff-faces'].intersection(tor)
for p in sorted([p for p in getattr(g,'geoms',[g]) if p.area>1],key=lambda p:-p.area)[:30]: print('  ',[round(x) for x in p.bounds],round(p.area,1))
