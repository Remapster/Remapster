import numpy as np,pickle,re
import shapely
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union,nearest_points
R=pickle.load(open('views/tr.pkl','rb'))
tun={k:v[0] for k,v in R.items() if k.startswith('tunnel')}
F=R['floor']; seaP=unary_union(R['sea'])
f=np.load('views/h.npy'); nan=~np.isfinite(f)
traced=[]
for t in re.findall(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',t[1])]
    traced.append((t[0],LineString(pts)))
def outer(p):
    x,y=p; i,j=int(x*2),int(y*2)
    return nan[max(0,j-3):j+4,max(0,i-3):i+4].any()
def dens(r):
    r=LineString(r.coords); n=int(r.length/0.5)
    return [r.interpolate(i*r.length/n).coords[0] for i in range(n)]
def runs(P,cls):
    c=[cls(p) for p in P]; n=len(P)
    # majority smooth
    c=[max(set(w:=[c[(i+k)%n] for k in range(-3,4)]),key=w.count) for i in range(n)]
    st=[i for i in range(n) if c[i]!=c[i-1]]
    if not st: return [(c[0],P+[P[0]])]
    out=[]
    for a,b in zip(st,st[1:]+[st[0]+n]): out.append((c[a%n],[P[i%n] for i in range(a,b+1)]))
    return out
def simp(P,t):
    # smooth a little then DP
    A=np.array(P); 
    if len(A)>9:
        B=A.copy()
        for i in range(1,len(A)-1):
            k=min(3,i,len(A)-1-i); B[i]=A[i-k:i+k+1].mean(0)
        A=B
    q=[tuple(int(round(v)) for v in p) for p in LineString(A).simplify(t).coords]
    return [p for i,p in enumerate(q) if i==0 or p!=q[i-1]]
areas={}
def put(a,s): areas.setdefault(a,[]).append(s)
used=set(); auto=[100]
def wid(P,pre='wall'):
    L=LineString(P).buffer(6); best=None
    for i,g in traced:
        if i in used: continue
        l=g.intersection(L).length
        if l>.6*g.length and (best is None or l>best[0]): best=(l,i)
    if best: used.add(best[1]); return best[1].replace('wall',pre)
    auto[0]+=1; return f'{pre}-{auto[0]}'
fid=[0]
def d(P,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in P)+(' Z' if close else '')
def shore(a,P):
    auto[0]+=1; put(a,(2,f'<path id="wall-{auto[0]}" class="rm-s-water_edge" data-layer="walls" d="{d(P)}"/>'))
def wall(a,P,cls='rm-s-wall',pre='wall',layer='walls',extra=''):
    c=P[0]==P[-1]; put(a,(2,f'<path id="{wid(P,pre)}" class="{cls}" data-layer="{layer}"{extra} d="{d(P[:-1] if c else P,c)}"/>'))
def floor(a,rings,cls='rm-f-floor_field',layer='floor-L0'):
    fid[0]+=1; put(a,(0,f'<path id="floor-{fid[0]}" class="{cls}" fill-rule="evenodd" data-layer="{layer}" d="{" ".join(d(r,True) for r in rings)}"/>'))
corners=[]
def snap(p,r=9):
    b=[q for q in corners if np.hypot(q[0]-p[0],q[1]-p[1])<=r]
    return min(b,key=lambda q:np.hypot(q[0]-p[0],q[1]-p[1])) if b else p
SH={'W':[(658,1165),(672,1164),(680,1158),(684,1146),(690,1137),(704,1131),(722,1128),(738,1130),(752,1128),(768,1130),(779,1128)],
'E':[(1045,1160),(1058,1162),(1072,1160),(1086,1163),(1102,1161),(1116,1163),(1129,1166),(1138,1174),(1143,1186),(1150,1194),(1166,1197)],
'B':[(248,853),(247,870),(244,889),(247,908),(244,928),(237,946),(223,951),(215,958),(217,970)]}
NW=[(656,1148),(660,1147),(664,1150),(664,1154),(658,1165)]
NE=[(1166,1197),(1160,1187),(1161,1182),(1165,1178)]
def fix(name,pcs):
    if name=='west-beach':
        for q in pcs:
            if q[0]=='shore': q[1]=SH['B']
    if name!='dunes': return
    i=[k for k,q in enumerate(pcs) if q[0]=='shore'][0]
    pcs[i-1][1].append((656,1141)); pcs[i:i+1]=[['open',[(656,1141),(656,1148)]],['skip',NW],['shore',SH['W']]]
    i=[k for k,q in enumerate(pcs) if q[0]=='shore'][1]
    pcs[i+1][1].insert(0,(1165,1171)); pcs[i:i+1]=[['shore',SH['E']],['skip',NE],['open',[(1165,1178),(1165,1171)]]]
# ---- cuts at exits
main=max(F,key=lambda p:p.area)
ctxLT=main.intersection(box(1440,650,1500,694)); main=main.difference(box(1440,600,1600,694))
ctxSel=main.intersection(box(860,1148,930,1190)); main=main.difference(box(860,1148,930,1300))
kon=[p for p in F if p.bounds[0]>1480][0]; ctxK=kon.intersection(box(1570,1376,1640,1416)); kon=kon.difference(box(1570,1376,1660,1430))
beach=[p for p in F if p.bounds[2]<400][0]
def big(g): return max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
main,kon,beach=map(big,(main,kon,beach))
cuts=[((1440,1500),694),((880,930),1148),((1570,1640),1376)]
tl=unary_union(list(tun.values()))
def cls(p):
    for (a,b),y in cuts:
        if a<=p[0]<=b and abs(p[1]-y)<.8: return 'open'
    q=Point(p)
    if tl.distance(q)<1.6: return 'open'
    if seaP.distance(q)<2.2: return 'shore'
    return 'wall'
mouth={}
for name,g in (('dunes',main),('konschtat-side',kon),('west-beach',beach)):
    rings=[]
    P=dens(g.exterior); full=[]
    rr=runs(P,cls)
    pcs=[]
    for c,Q in rr:
        S=simp(Q,1.5) if c=='wall' else simp(Q,1.8) if c=='shore' else [tuple(int(round(v)) for v in Q[0]),tuple(int(round(v)) for v in Q[-1])]
        pcs.append([c,S])
    fix(name,pcs)
    print(name,[(c,len(S),S[0],S[-1]) for c,S in pcs])
    for c,S in pcs:
        corners+= [S[0],S[-1]] if c!='open' else []
        full+=S[:-1]
        if c=='wall':
            wall(name,S)
        elif c=='shore': shore(name,S)
    rings.append(full)
    for h in g.interiors:
        q=Polygon(h)
        if q.area<20 : continue
        if abs(q.centroid.x-969)<4 and abs(q.centroid.y-938)<4:
            S=[(970,930),(978,937),(969,946),(962,939),(970,930)]; wall(name,S,'rm-s-wall_built')
        else:
            S=simp(dens(h)+[h.coords[0]],1.5 if q.area>500 else 0.9); S[-1]=S[0]; wall(name,S)
        rings.append(S[:-1])
    floor(name,rings)
# sea cliffs
for g in R['sea']:
    def c2(p):
        if outer(p): return 'open'
        if any(k.distance(Point(p))<2.6 for k in (main,kon,beach)): return 'open'
        if tl.distance(Point(p))<1.6: return 'open'
        return 'wall'
    for c,Q in runs(dens(g.exterior),c2):
        L=LineString(Q).length
        if c!='wall' or L<12: 
            if c=='wall':print('short',Q[0],L)
            continue
        S=simp(Q,1.6); S[0]=snap(S[0]);S[-1]=snap(S[-1])
        if (658,1165) in S: i=S.index((658,1165)); S=NW+S[i+1:]
        if (1166,1197) in S: i=S.index((1166,1197)); S=S[3:i]+NE
        print('sea cliff',S[0],S[-1],len(S)); wall('coast',S)
pickle.dump((areas,used,auto,fid),open('views/areas.pkl','wb'))
for k,g in tun.items(): print(k,[tuple(int(round(v)) for v in p) for p in g.simplify(1.0).exterior.coords])
