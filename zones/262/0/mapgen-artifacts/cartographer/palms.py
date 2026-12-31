import re
F='out/drawing.svg'; t=open(F).read()
ids=set(re.findall(r'id="([^"]+)"',t))
def nxt(k):
    n=1+max([int(i.split('-')[1]) for i in ids if re.fullmatch(k+r'-\d+',i)] or [0]); ids.add(f'{k}-{n}'); return f'{k}-{n}'
# axis v: banks run north-south, trunk along x (v = y); h: the other way
C=[('north-centre','v',853,'wall-65','wall-37'),('north-centre','v',883,'wall-65','wall-37'),
('north','v',725,'wall-76','wall-67'),('north','v',755,'wall-76','wall-67'),
('south-west','v',1205,'wall-6','wall-54'),('south-west','v',1235,'wall-6','wall-54'),
('south-centre','v',1269,'wall-49','wall-88'),('south-centre','v',1299,'wall-49','wall-88'),
('west','h',589,'wall-95','wall-10'),('west','h',619,'wall-95','wall-10')]
RANGE={'wall-49':(1240,1320),'wall-88':(1240,1320)}
pts={};cuts={};add={}
def load(w):
    d=re.search(rf'<path id="{w}" [^>]* d="([^"]+)"',t).group(1); assert 'Z' not in d
    return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
def cross(p,ax,v,w):
    k=1 if ax=='v' else 0; r=[]
    for i,(a,b) in enumerate(zip(p,p[1:])):
        lo,hi=sorted((a[k],b[k]))
        if a[k]!=b[k] and lo<=v<hi:
            s=(v-a[k])/(b[k]-a[k]); q=a[1-k]+s*(b[1-k]-a[1-k])
            x,y=(q,v) if k else (v,q)
            if w in ('wall-49','wall-88') and not (1140<x<1225): continue
            r.append((i+s,q))
    assert len(r)==1,(w,v,r); return r[0]
for g,ax,m,w1,w2 in C:
    e=[]
    for w,sgn in ((w1,-1),(w2,1)):
        p=pts.setdefault(w,load(w)); k=1 if ax=='v' else 0
        a,b=cross(p,ax,m-3,w),cross(p,ax,m+3,w)
        lo,hi=sorted((a[0],b[0])); mid=[p[i][1-k] for i in range(len(p)) if lo<i<hi]
        q=[a[1],b[1]]+mid
        end=round(max(sgn*z for z in q)+2)*sgn
        P=[(round(z[1]),v) if k else (v,round(z[1])) for z,v in ((a,m-3),(b,m+3))]
        cuts.setdefault(w,[]).append((lo,hi,*( P if a[0]<b[0] else P[::-1])))
        e.append((P,end))
    (A,ea),(B,eb)=e
    c=[(ea,m-3),(eb,m-3),(eb,m+3),(ea,m+3)] if ax=='v' else [(m-3,ea),(m+3,ea),(m+3,eb),(m-3,eb)]
    s=lambda q:' L'.join(f'{x},{y}' for x,y in q)
    x=f'<path id="{nxt("floor")}" class="rm-f-floor_field" data-layer="floor-L0" d="M{s(c)} Z"/>\n'
    for i in (0,1): x+=f'<path id="{nxt("wall")}" class="rm-s-detail" data-layer="walls" d="M{s([A[i],B[i]])}"/>\n'
    add[g]=add.get(g,'')+x; print(g,x)
for w,cs in cuts.items():
    p=pts[w]; cs.sort(); out=[]; cur=[]; pos=-1; start=None
    for lo,hi,P,Q in cs+[(1e9,1e9,None,None)]:
        seg=([start] if start else [])+[p[i] for i in range(len(p)) if pos<i<lo]+([P] if P else [])
        out.append([q for i,q in enumerate(seg) if i==0 or q!=seg[i-1]]); start,pos=Q,hi
    old=re.search(rf'<path id="{w}" [^>]*/>',t).group(0); new=[]
    for i,q in enumerate(out):
        e=re.sub(r' d="[^"]+"',' d="M'+' L'.join(f'{a},{b}' for a,b in q)+'"',old)
        if i: e=e.replace(f'id="{w}"',f'id="{nxt("wall")}"')
        new.append(e)
    t=t.replace(old,'\n'.join(new)); print('\n'.join(new))
for g,x in add.items():
    i=t.index(f'<g id="{g}"'); j=t.index('</g>',i); t=t[:j]+x+t[j:]
open(F,'w').write(t)
