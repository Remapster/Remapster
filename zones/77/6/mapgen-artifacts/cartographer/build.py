import re
from collections import defaultdict
traced={m[1]:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])] for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open('walls.svg').read())}
D={'N':(0,-1),'E':(1,0),'S':(0,1),'W':(-1,0)}; OP={'N':'S','S':'N','E':'W','W':'E'}
P={}
for y,xs in {384:(736,864,992),640:(864,1120),768:(1120,1248),896:(608,864,1376),1024:(608,736,864,1376,1504),1152:(608,864,1376),1280:(1120,1248),1408:(864,1120),1664:(736,864,992)}.items():
    for x in xs: P[x,y]=('room','NESW')
for c,a in {(608,640):'NES',(608,1408):'NES',(1120,1024):'NESW'}.items(): P[c]=('hall',a)
for c,a in {(992,512):'EW',(992,640):'EW',(864,768):'NS',(736,896):'EW',(736,1152):'EW',(864,1280):'NS',(992,1408):'EW',(992,1536):'EW'}.items(): P[c]=('stairs',a)
for c,a in {(608,384):'ES',(864,512):'NE',(1120,512):'SW',(1248,640):'SW',(1504,896):'SW',(1504,1152):'NW',(1248,1408):'NW',(1120,1536):'NW',(864,1536):'ES',(608,1664):'NE'}.items(): P[c]=('bend',a)
CLOSED={frozenset({(736,1024),(864,1024)}),frozenset({(1376,1024),(1504,1024)})}
def reach(c): return {'room':58,'hall':186,'stairs':58,'bend':58}[P[c][0]]
def end(c,d): return (c[0]+D[d][0]*reach(c),c[1]+D[d][1]*reach(c))
links={}
for c in P:
    for d in P[c][1]:
        e=end(c,d); t=(e[0]+12*D[d][0],e[1]+12*D[d][1])
        for q in P:
            if q!=c and OP[d] in P[q][1] and end(q,OP[d])==t and frozenset({c,q}) not in CLOSED: links[c,d]=q
def cell(c): return 'ABCDEFGHIJKLMNO'[(c[0]-64)//128]+'-'+str((c[1]-64)//128+1)
def cross(p,q,a,b):
    o=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return o(p,q,a)*o(p,q,b)<0 and o(a,b,p)*o(a,b,q)<0
# check: a traced wall across each link's middle? and across each closed side?
print('links',len(links)//2)
for c in P:
    for d in P[c][1]:
        e=end(c,d); s=D[d]; hits=[]
        for off in (-3.3,0.3,3.3):
            p=(e[0]-9*s[0]+off*abs(s[1])+.01,e[1]-9*s[1]+off*abs(s[0])+.01); q=(p[0]+16*s[0],p[1]+16*s[1])
            hits.append(any(cross(p,q,a,b) for l in traced.values() for a,b in zip(l,l[1:])))
        if any(hits)==((c,d) in links): print('CHECK',cell(c),P[c][0],d,(c,d) in links,hits)
seen={(608,384)};st=[(608,384)]
while st:
    c=st.pop()
    for (a,d),q in links.items():
        if a==c and q not in seen: seen.add(q); st.append(q)
print('reached',len(seen),'of',len(P))
def outline(c):
    x,y=c;k,a=P[c]
    if k=='room': r=[(-58,-58),(58,-58),(58,58),(-58,58)]
    elif k=='stairs': r=[(-58,-24),(58,-24),(58,24),(-58,24)] if a=='EW' else [(-24,-58),(24,-58),(24,58),(-24,58)]
    else:
        h,l=(124,186) if k=='hall' else (24,58); w=24; r=[]
        sides={'N':[(-w,-h),(-w,-l),(w,-l),(w,-h)],'E':[(h,-w),(l,-w),(l,w),(h,w)],'S':[(w,h),(w,l),(-w,l),(-w,h)],'W':[(-h,w),(-l,w),(-l,-w),(-h,-w)]}
        cor={'N':(-h,-h),'E':(h,-h),'S':(h,h),'W':(-h,h)}
        for d in 'NESW': r+=[cor[d]]+(sides[d] if d in a else [])
        r=[p for i,p in enumerate(r) if p!=r[i-1]]
        r=[p for i,p in enumerate(r) if not ((r[i-1][0]==p[0]==r[(i+1)%len(r)][0]) or (r[i-1][1]==p[1]==r[(i+1)%len(r)][1]))]
    return [(x+p,y+q) for p,q in r]
G=7
def walls(c):
    """floor ring with the necks to the E and S, and the wall lines between the openings"""
    ring=outline(c); fl=[];lines=[[]]
    for i,p in enumerate(ring):
        q=ring[(i+1)%len(ring)]; fl.append(p); lines[-1].append(p)
        for d in P[c][1]:
            e=end(c,d)
            if (c,d) in links and min(p[0],q[0])<=e[0]<=max(p[0],q[0]) and min(p[1],q[1])<=e[1]<=max(p[1],q[1]):
                ux,uy=[(v>0)-(v<0) for v in (q[0]-p[0],q[1]-p[1])]
                a=(e[0]-G*ux,e[1]-G*uy);b=(e[0]+G*ux,e[1]+G*uy); n=D[d]
                if d in 'ES':   # this piece owns the neck
                    a2=(a[0]+12*n[0],a[1]+12*n[1]);b2=(b[0]+12*n[0],b[1]+12*n[1])
                    fl+=[a,a2,b2,b]; lines[-1]+=[a,a2]; lines.append([b2,b])
                else: lines[-1].append(a); lines.append([b])
    if len(lines)==1: return fl,[ring+[ring[0]]]
    last=lines.pop(); lines[0]=last+lines[0]
    return fl,lines
used=set()
def near(line):
    """traced id with most points along this line"""
    best=(0,None)
    def dist(p):
        m=1e9
        for a,b in zip(line,line[1:]):
            L=(b[0]-a[0])**2+(b[1]-a[1])**2
            t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/L)) if L else 0
            m=min(m,((p[0]-a[0]-t*(b[0]-a[0]))**2+(p[1]-a[1]-t*(b[1]-a[1]))**2)**.5)
        return m
    for i,l in traced.items():
        if i in used: continue
        n=0
        for a,b in zip(l,l[1:]):
            L=abs(a[0]-b[0])+abs(a[1]-b[1])
            if dist(((a[0]+b[0])/2,(a[1]+b[1])/2))<=5: n+=L
        if n>best[0]: best=(n,i)
    if best[1] and best[0]>8: used.add(best[1]); return best[1]
PART={(864,640):'N',(1120,768):'W',(864,896):'E',(608,1024):'W',(1376,1024):'E',(864,1152):'E',(1120,1280):'W',(864,1408):'S'}
out=[];n=0
def path(l,close=False):
    global n
    i=near(l)
    if not i: n+=1; i='wall-%d'%n
    ds='M'+' L'.join('%d,%d'%p for p in (l[:-1] if close else l))+(' Z' if close else '')
    return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{ds}"/>'
NAME={'room':'Room','hall':'Hall','stairs':'Stair corridor','bend':'Bend'}
for k,(c,(kind,_)) in enumerate(sorted(P.items(),key=lambda t:(t[0][1],t[0][0]))):
    fl,ls=walls(c); cl=cell(c)
    o=[f'<g id="{kind}-{cl.lower()}" data-name="{NAME[kind]} {cl}">']
    d='M'+' L'.join('%d,%d'%p for p in fl)+' Z'
    x,y=c
    oct_=[(x-6,y-3),(x-3,y-6),(x+3,y-6),(x+6,y-3),(x+6,y+3),(x+3,y+6),(x-3,y+6),(x-6,y+3)]
    ex=''
    if kind=='hall': d+=' M'+' L'.join('%d,%d'%p for p in oct_)+' Z'; ex=' fill-rule="evenodd"'
    o.append(f'<path id="floor-{k+1}" class="rm-f-floor_built" data-layer="floor-L0"{ex} d="{d}"/>')
    o+=[path(l,l[0]==l[-1]) for l in ls]
    if kind=='hall': o.append(path(oct_+[oct_[0]],True))
    if c in PART:
        s=PART[c]; u=D[s]; v=(-u[1],u[0]); r=29
        f=lambda a,b:(x+a*u[0]+b*v[0],y+a*u[1]+b*v[1])
        o.append(path([f(r,-r),f(-r,-r),f(-r,r),f(r,r)])); o.append(path([f(58,0),f(0,0)]))
    out.append('\n'.join(o+['</g>']))
import subprocess
s=open('drawing.svg').read()
s=re.sub(r'</svg>\s*$','\n'.join(out)+'\n</svg>\n',s)
open('out/drawing.svg','w').write(s)
print('walls own ids',n,'traced used',len(used))
