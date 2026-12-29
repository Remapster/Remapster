import re,math
f='scratch/build.py'; s=open(f).read()
new={'NE':[(1220,870),(1219,876),(1221,882),(1224,887),(1228,891),(1233,893),(1238,892),(1242,889)],
'SE':[(1050,1093),(1045,1092),(1040,1092),(1035,1094),(1031,1098),(1028,1102),(1028,1107),(1030,1112)],
'NW':[(950,932),(952,936),(952,941),(950,945),(946,949),(941,950),(937,950),(934,948)][::-1]}
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
far=lambda P,Q:max(min(dist(p,a,b) for a,b in zip(Q,Q[1:])) for p in P)
for k,v in new.items():
    m=re.search(rf'^lip{k}=(.*)$',s,re.M); old=eval(m[1])
    assert old[0]==v[0] and old[-1]==v[-1]
    print(k,'px off:',round(far(v,old),1),round(far(old,v),1))
    s=s.replace(m[0],f'lip{k}={v}')
a='''data-layer="walls" d="{D(p)}"/>' for i,p in P]'''
assert s.count(a)==1
s=s.replace(a,'''data-layer="walls"{' data-unreached="1"' if i in ('wall-1','wall-2') else ''} d="{D(p)}"/>' for i,p in P]''')
open(f,'w').write(s)
