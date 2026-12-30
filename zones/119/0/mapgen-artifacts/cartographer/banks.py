import sys; sys.path.insert(0,'.')
import numpy as np, measure as M, json
from shapely.geometry import LineString
S={'a':[(560,615),(568,652),(586,663),(593,680),(632,687)],
'b':[(656,712),(657,744),(667,750),(745,748),(755,727),(772,717),(789,692),(885,688)],
'c':[(945,776),(945,816),(939,838),(920,851),(911,888)],
'd':[(854,943),(826,945),(819,950)],
'e':[(661,1039),(627,1047),(616,1067),(586,1071)],
'f':[(528,1161),(532,1192),(552,1203),(568,1227),(587,1241),(601,1261),(679,1267),(690,1283),(711,1298),(719,1334)],
'g':[(999,942),(1028,946),(1042,968),(1127,974),(1140,948),(1158,944),(1237,944)]}
F,k,o=M.heights('L0',480,580,1280,1380)
def h(x,y):
    c=int((x-o[0])*k); r=int((y-o[1])*k); return F[r,c]
def prof(p,n,R=14):
    t=np.arange(-R,R+.01,.25); return t,np.array([h(*(p+n*s)) for s in t])
def edge(t,v,t0,s,base):
    # walk outward from road; first step >=2.5 over 1.5 px or gap => face; upper edge = first finite after it that is flat
    idx=[i for i in (np.argsort(s*t)) if s*t[i]>=s*t0]
    last=base; lt=t0
    for i in idx:
        if np.isfinite(v[i]):
            if v[i]-last>2.2 : return t[i],v[i]-base
            if abs(t[i]-lt)>=1: last=v[i]; lt=t[i]
    return None,None
if __name__=='__main__':
  for n,p in S.items():
    L=LineString(p); print('==',n,L.length)
    for d in np.arange(0,L.length,4):
        q=np.array(L.interpolate(d).coords[0]); a=np.array(L.interpolate(max(d-4,0)).coords[0]); b=np.array(L.interpolate(min(d+4,L.length)).coords[0])
        u=(b-a)/np.hypot(*(b-a)); nn=np.array([-u[1],u[0]])
        t,v=prof(q,nn)
        w=(abs(t)<=5)&np.isfinite(v)
        if not w.any(): print(d,q.round(),'none'); continue
        base=v[w].min(); low=t[w&(v<base+.8)]; c=np.median(low)
        r=[edge(t,v,c,s,base) for s in(-1,1)]
        fmt=lambda r: 'open' if r[0] is None else f'{r[0]:+.1f}/{r[1]:.0f}y'
        print(int(d),q.round().astype(int),f'road {base:.0f} c{c:+.1f}',fmt(r[0]),fmt(r[1]))
