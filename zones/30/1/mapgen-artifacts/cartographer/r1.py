import re
p='out/drawing.svg'; s=open(p).read()
def get(i): return re.search(rf'<path id="{i}"[^>]*? d="([^"]*)"',s)[1]
def put(i,d):
    global s
    o=re.search(rf'<path id="{i}"[^>]*?/>',s)[0]; s=s.replace(o,re.sub(r' d="[^"]*"',f' d="{d}"',o))
P=lambda t:[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',t)]
D=lambda c,z=False:'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')
def rep(c,a,b,new):   # replace what lies between points a and b (kept)
    i=c.index(a); j=c.index(b); return c[:i+1]+new+c[j:] if i<j else c[:j+1]+new[::-1]+c[i:]
SW=[(853,907),(861,910),(868,910),(874,907),(880,910),(881,922)]
UP=[(914,829),(913,838),(914,841)]; LOW=[(905,857),(904,851),(899,849),(894,850),(889,850),(885,853)]
# F001, F002
w4=P(get('wall-4')); w5=P(get('wall-5'))
i=w4.index((915,818)); up=w4[:i+1]+UP
low=LOW+w4[w4.index((879,866)):]; low=rep(low,(850,900),(882,934),SW)
w5=rep(w5,(901,865),(932,835),[(905,857),(914,841)])
f=P(get('floor-3')); a=f.index((915,818)); b=f.index((932,835)); c=f.index((879,866)); d=f.index((901,865))
nu=f[:a+1]+UP+f[b:]; nl=rep(LOW+f[c:d+1],(850,900),(882,934),SW)
nw=max(int(n) for n in re.findall(r'id="wall-(\d+)"',s))+1; nf=max(int(n) for n in re.findall(r'id="floor-(\d+)"',s))+1
put('wall-4',D(up)); put('wall-5',D(w5)); put('floor-3',D(nu,True))
o=re.search(r'<path id="floor-3"[^>]*?/>',s)[0]
s=s.replace(o,o+'\n'+o.replace('"floor-3"',f'"floor-{nf}"').replace(D(nu,True),D(nl,True)))
o=re.search(r'<path id="wall-4"[^>]*?/>',s)[0]
s=s.replace(o,o+'\n'+o.replace('"wall-4"',f'"wall-{nw}"').replace(D(up),D(low)))
# F003
old=get('wall-2'); pit=[(1332,1099),(1340,1101),(1352,1100),(1360,1102),(1364,1108),(1362,1116),(1362,1125),(1363,1133),(1356,1140),(1349,1139),(1340,1138),(1333,1140),(1326,1134),(1324,1127),(1327,1121),(1325,1113),(1326,1105)]
subs=['M'+q.strip() for q in get('floor-1').split('M')[1:]]
k=next(k for k,q in enumerate(subs) if set(P(q))==set(P(old))); subs[k]=D(pit,True); put('wall-2',D(pit,True))
print([q for q in P(subs[0]) if 1280<q[0]<1345 and 1160<q[1]<1235])
for bx in(None,):
    r=P(subs[0]); q=[v for v in r if 1290<=v[0]<=1312 and 1196<=v[1]<=1212]; print('corner',q)
    ia,ib=r.index(q[0]),r.index(q[-1]); new=[(1311,1198),(1302,1196),(1297,1199),(1295,1205),(1293,1210)]
    if r[ia-1][0]<r[ib+1][0]: new=new[::-1]
    for name in('wall-1','floor-1'):
        c=P(get('wall-1')) if name=='wall-1' else r
        ia,ib=c.index(q[0]),c.index(q[-1]); c=c[:ia]+new+c[ib+1:]
        if name=='wall-1': put('wall-1',D(c,True))
        else: subs[0]=D(c,True); put('floor-1',' '.join(subs))
# F004
c=P(get('wall-17')); put('wall-17',D([(977,945),(966,936)]+c[1:]))
c=P(get('wall-18')); put('wall-18',D(c[:-1]+[(973,1012),(977,1007)]))
c=P(get('wall-19')); put('wall-19',D([(970,1001)]+c[1:-1]+[(970,950)]))
open(p,'w').write(s); print('new',nw,nf)
