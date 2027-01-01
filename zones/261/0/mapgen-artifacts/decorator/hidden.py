# length of wall-3 under the giant tree's silhouette, for the old stencil and the new one
import re,glob
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
def flat(d):
    t=re.findall(r'[A-Za-z]|-?\d*\.?\d+',d);subs=[];cur=[];i=0;c=None;p=(0,0)
    def take(n):
        nonlocal i
        v=[float(x) for x in t[i:i+n]];i+=n;return v
    while i<len(t):
        if t[i].isalpha():
            c=t[i];i+=1
            if c in'Zz':
                subs.append(cur);cur=[];continue
        if c=='M': p=tuple(take(2));cur=[p];subs.append(cur) if 0 else None;c='L'
        elif c=='L': p=tuple(take(2));cur.append(p)
        elif c in 'QC':
            v=take(4 if c=='Q' else 6);P=[p]+[tuple(v[k:k+2]) for k in range(0,len(v),2)]
            for s in range(1,9):
                q=P;u=s/8
                while len(q)>1:q=[(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u) for a,b in zip(q,q[1:])]
                cur.append(q[0])
            p=P[-1]
        else: raise SystemExit('command '+c)
    if cur: subs.append(cur)
    return subs
def sil(name):
    s=open(f'style/stencils/{name}.svg').read();s=s[s.index('<symbol'):]
    return unary_union([Polygon(q).buffer(1) for m in re.finditer(r'<path[^>]*class="[^"]*rm-f-[^"]*"[^>]*?\sd="([^"]+)"',s) for q in flat(m[1]) if len(q)>3])
from shapely.affinity import translate,scale
d=re.search(r'id="wall-3"[^>]*? d="([^"]+)"',open('drawing.svg').read())[1]
w=LineString(flat(d)[0])
names=[g.split('/')[-1][:-4] for g in glob.glob('style/stencils/*') if g.endswith(('canopy.svg','tree-adoulin.svg'))];print(names)
for n in names:
    try: S=sil(n)
    except BaseException as e: print(n,e);continue
    if 'adoulin' in n:
        r={(x,y):w.intersection(translate(S,x-20.5,y-36)).length for x in range(935,976) for y in range(667,712)}
        print('new 963,673',r[963,673]); 
        for lim in (20,10,5,0.01):
            k=[(((x-963)**2+(y-673)**2)**.5,x,y) for (x,y),v in r.items() if v<lim];print('hidden under',lim,':',min(k) if k else None)
    else: print('old',w.intersection(translate(scale(S,1.05,1.05,origin=(0,0)),931.5,619.3)).length)
for n in names:
    if 'adoulin' in n: print({(x,y):round(w.intersection(translate(sil(n),x-20.5,y-36)).length,1) for y in range(666,671) for x in range(960,967,2)})
