import re,json,sys
from shapely.geometry import LineString,Point
P='out/drawing.svg'; s=open(P).read()
t=next(r for r in json.load(open('cartographer.feedback.json'))['remarks'] if r['id']=='terrace-cliffs-unbroken')['text']
cl={}
for m in re.finditer(r'\((\d+)\) [^:]*?: ((?:\d+,\d+[ .]?)+)',t):
    cl[int(m[1])]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])]
assert len(cl)==19,sorted(cl)
g=s[s.index('<g id="terraces"'):]; g=g[:g.index('</g>')]
ex={m[1]:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])] for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',g)}
used=set(); new=[]
for k,pts in cl.items():
    L=LineString(pts); iv=[]
    for i,q in ex.items():
        near=[p for p in q if L.distance(Point(p))<=5]
        if len(near)<2: continue
        if len(near)<len(q): print('cliff',k,i,'only',len(near),'of',len(q),'points near')
        a,b=near[0],near[-1]; da,db=L.project(Point(a)),L.project(Point(b))
        if da>db: a,b,da,db=b,a,db,da
        if db-da<2: continue
        iv.append((da,db,a,b,i)); used.add(i)
    iv.sort(); cur=0; last=pts[0]; first=True
    print('cliff',k,round(L.length),[(round(a),round(b),i) for a,b,_,_,i in iv])
    d=[L.project(Point(p)) for p in pts]
    def fill(a,A,b,B,head,tail):
        mid=[p for p,x in zip(pts,d) if a+(0 if head else 4)<x<b-(0 if tail else 4) and p not in(A,B)]
        r=([A]if A else [])+mid+([B] if B else [])
        if len(r)>1 and LineString(r).length>1.5: new.append((k,r))
    pa,pA=0,pts[0]
    for a,b,A,B,i in iv:
        if a>pa and A!=pA and (pa>0 or a>3): fill(pa,pA,a,A,pa==0,False)
        pa,pA=max(b,pa),B if b>=pa else pA
    if L.length-pa>3: fill(pa,pA,L.length,pts[-1],pa==0,True)
print('unused',set(ex)-used)
json.dump(new,open('scratch/new.json','w'))
for k,r in new: print(k,round(LineString(r).length),r)
