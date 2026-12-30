import re,sys
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from shapely import affinity
def path(d):
    subs=[];cur=[];p=(0,0);cmd=None
    t=re.findall(r'[A-Za-z]|-?\d*\.?\d+',d);i=0
    def n(k):
        nonlocal i
        v=[float(x) for x in t[i:i+k]];i+=k;return v
    while i<len(t):
        if t[i].isalpha(): cmd=t[i];i+=1
        if cmd=='Z':
            subs.append(cur);cur=[];continue
        if cmd=='M':
            if cur:subs.append(cur)
            p=tuple(n(2));cur=[p];cmd='L'
        elif cmd=='L': p=tuple(n(2));cur.append(p)
        elif cmd=='H': p=(n(1)[0],p[1]);cur.append(p)
        elif cmd=='V': p=(p[0],n(1)[0]);cur.append(p)
        elif cmd in'CQ':
            v=n(6 if cmd=='C' else 4);c=[p]+[tuple(v[k:k+2]) for k in range(0,len(v),2)]
            for s in range(1,9):
                u=s/8;q=c
                while len(q)>1:q=[((1-u)*a[0]+u*b[0],(1-u)*a[1]+u*b[1]) for a,b in zip(q,q[1:])]
                cur.append(q[0])
            p=c[-1]
        else: raise Exception(cmd)
    if cur:subs.append(cur)
    return subs
sym=re.search(r'<g class="rm-f-tree">(.*?)</g>',open('style/stencils/tree.svg').read(),re.S).group(1)
shape=unary_union([Polygon(s).buffer(0) for d in re.findall(r' d="([^"]+)"',sym) for s in path(d)])
A=lambda s,k:(re.search(r'\s'+k+r'="([^"]*)"',s) or [0,None])[1]
dec=open('out/decor.svg').read()
trees={};road={};water=[];hills=[]
for e in re.findall(r'<(?:path|use)[^>]*>',dec):
    i=A(e,'id')
    if i.startswith('tree.'):
        x,y,w,h=[float(A(e,k)) for k in('x','y','width','height')]
        s=affinity.scale(shape,w/44,h/52,origin=(0,0));s=affinity.translate(s,x,y)
        m=re.search(r'translate\(([\d.]+) 0\)',e)
        if m: s=affinity.translate(affinity.scale(s,-1,1,origin=(0,0)),float(m[1]),0)
        trees[i]=s
    elif i.startswith('road'): road[i]=unary_union([Polygon(s).buffer(0) for s in path(A(e,'d'))])
    elif i.startswith('water'): water+=[Polygon(s).buffer(0) for s in path(A(e,'d'))]
R=unary_union(list(road.values()));W=unary_union(water)
L=unary_union([LineString(s) for e in re.findall(r'<path[^>]*>',open('drawing.svg').read()) if 'class="rm-s-' in e for s in path(A(e,'d')) if len(s)>1])
if __name__=='__main__':
    for i,s in trees.items():
        o=min((s.distance(u),j) for j,u in trees.items() if j!=i)
        if sys.argv[1:] and i not in sys.argv[1:]: continue
        print(i,[round(b,1) for b in s.bounds],'road %.1f (area %.1f) water %.1f wall %.1f tree %.1f %s'%(s.distance(R),s.intersection(R).area,s.distance(W),s.distance(L),*o))
