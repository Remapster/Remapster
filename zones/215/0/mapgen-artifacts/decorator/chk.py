from f import *
C1=paths('out/decor.svg'); C0=paths('decor.svg')
print('differs',[k_ for k_ in C0 if C0[k_][1]!=C1.get(k_,(0,0))[1]], len(C0),len(C1))
a=open('decor.svg').read().split('\n'); b=open('out/decor.svg').read().split('\n'); print('lines changed',[re.search('id="([^"]*)"',x)[1] for x,y in zip(a,b) if x!=y],len(a)==len(b))
L=unary_union([poly(C1[f'cliff-{i}'][1]) for i in range(1,7)]); fa=poly(C1['cliff-faces'][1]); w=poly(C1['ways-east'][1]); w0=poly(C0['ways-east'][1])
print('faces on tor',round(fa.intersection(tor).area,3),'faces on ground',round(fa.intersection(G).area,3),'ways on tor',round(w.intersection(tor).area,3),'rock w/o colour',round(rock.difference(fa).area,2))
d=w.symmetric_difference(w0).buffer(-.03); print('ways differ outside Tor hole+5:',d.difference(H.buffer(5)).area)
co=set(re.findall(r'[\d.]+',C1['cliff-faces'][1])); print('faces off quarter',sum((float(x)*4)%1>1e-6 for x in co),len(co))
ex=L.intersection(tor.buffer(-.25)).area; print('ink deeper than .25 on a ledge',round(ex,3))
cn=tor.difference(L).buffer(-.05)
low=[(1369.3,1114.5),(1368.5,1090.5),(1352.3,1134.5),(1355,1142.2),(1366.3,1078.8)]
for x,y in low:
    p=min(getattr(cn,'geoms',[cn]),key=lambda q:q.distance(Point(x,y))); print((x,y),[round(t,1) for t in p.bounds],round(p.area,1),round(p.distance(Point(x,y)),2))
op=tor.union(G).difference(L); 
for n,q in dict(up1=[(1374,1098),(1371.4,1095.8),(1370.3,1093.5)],up2=[(1371,1103),(1368,1106.5),(1366.3,1107.3)]).items(): print(n,'line across',L.intersection(LineString(q)).length)
