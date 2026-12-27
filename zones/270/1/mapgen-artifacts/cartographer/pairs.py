import sys; sys.path.insert(0,'scratch')
from build import *
J="""5f43ae 18f58s;18f58e af535s;fa3ees bc06bs;3b72ee 185d2s;5126fe bc06be;185d2e 18c43s;9b758s e4889e;18c43e e30b2s;1e8a7e c37a0s;c37a0e cf4a6s
cf4a6e e3762e;e3762s 7e852s;c16c1e a8b3be;a8b3bs 6bfc6e;7e852e 6bfc6s;0f0a0s bebc5e;0f0a0e c16c1s;bebc5s f3242s;bfb6de 5dc12s;bfb6ds 04da3s
04da3e 8b3d9s;8b3d9e a7c77e;a7c77s 5f43as;d7577s 1b3cbs;d7577e 5e27bs;5e27be e2c2ds;e2c2de 74451s;74451e 187d8s;187d8e 1b3cbe;c540es 2471ds
c540ee 2471de;a7137s c0569s;a7137e 395d9e;c0569e 395d9s;7d3e2e 2e54ae;8fa58e dfc6ee;dfc6es 2e54as;70921s da311s;70921e da311e;8d92ce 57022s
cff93s 9afccs;cff93e 9afcce;99f9ae 99f9as;9f1d0s 191fae;9f1d0e 191fas;e4889s 9b758e;5126fs fa3eee;01c95s ae0aes;ae0aee 01c95e"""
for j in re.split(r'[;\n]',J):
    a,b=j.split(); f=lambda t:L[t[:5]][0 if t[5]=='s' else -1]
    p,q=f(a),f(b); e=edge(p,q); l=LineString([p,*e,q]).length
    print(a,p,b,q,'gap',round(math.dist(p,q)),'way',round(l),[(round(x),round(y)) for x,y in e] if l>9 else '')
for k,v in L.items():
    far=[(int(x),int(y),round(min(r.distance(Point(x,y)) for r in rings),1)) for x,y in v]
    far=[f for f in far if f[2]>4]
    if far: print('FAR',k,far)
