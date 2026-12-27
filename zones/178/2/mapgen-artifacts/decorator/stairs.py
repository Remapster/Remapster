import re
L={}
def add(g,i,a,b): L.setdefault(g,[]).append((i,a,b))
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def inset(a,b,d=1.5):
    n=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    return lerp(a,b,d/n),lerp(b,a,d/n)
def along(P,n):
    seg=[((q[0]-p[0])**2+(q[1]-p[1])**2)**.5 for p,q in zip(P,P[1:])]; T=sum(seg); out=[]
    for k in range(n+1):
        s=T*k/n
        for (p,q),l in zip(zip(P,P[1:]),seg):
            if s<=l+1e-6: out.append(lerp(p,q,min(1,s/l))); break
            s-=l
    return out
def xat(P,y):
    for p,q in zip(P,P[1:]):
        if min(p[1],q[1])<=y<=max(p[1],q[1]) and p[1]!=q[1]: return p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])
def yat(P,x):
    for p,q in zip(P,P[1:]):
        if min(p[0],q[0])<=x<=max(p[0],q[0]) and p[0]!=q[0]: return p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])
W=[(301,448),(301,462),(296,483)]; E=[(340,448),(340,464),(344,487)]
S=[(342,536),(370,531),(384,526)]; N=[(344,487),(366,493),(384,498)]
t=[]
for y in range(452,483,5): t.append(((xat(W,y),y),(xat(E,y),y)))
o=along([(xat(W,482),482),(296,483),(302,506),(324,530),(342,536),(352,yat(S,352))],8)
i=along([(xat(E,482),482),(344,487),(352,yat(N,352))],8)
t+=list(zip(o,i))[1:]
for x in range(357,383,5): t.append(((x,yat(S,x)),(x,yat(N,x))))
for k,(a,b) in enumerate(t,1):
    a,b=inset(a,b)
    add('northwest-way',f'stairs-west-{k}',a,b)
    add('northeast-way',f'stairs-east-{k}',(2048-a[0],a[1]),(2048-b[0],b[1]))
G={1:'northwest-way',2:'northeast-way',3:'southwest-way',4:'southeast-way',5:'central-way',6:'central-way',7:'northeast-chamber',8:'southwest-chamber'}
for k in range(4):
    for n,(mx,my) in {1:(0,0),2:(1,0),3:(0,1),4:(1,1)}.items():
        y=757-4*k; y=1792-y if my else y
        a,b=(569.5,y),(582.5,y)
        if mx: a,b=(2048-a[0],y),(2048-b[0],y)
        add(G[n],f'stairs-platform-{n}-{k+1}',a,b)
    d=2.83*k
    a,b=inset((752+d,700+d),(764+d,688+d))
    for n,(mx,my) in {5:(0,0),7:(1,0),8:(0,1),6:(1,1)}.items():
        f=lambda p:(2048-p[0] if mx else p[0],1920-p[1] if my else p[1])
        add(G[n],f'stairs-platform-{n}-{k+1}',f(a),f(b))
f=lambda p:','.join(f'{v:.1f}'.rstrip('0').rstrip('.') for v in p)
o=open('out/decor.svg').read()
o=re.sub(r'<path id="stairs-[^>]*/>\n','',o)
for g,l in L.items():
    s=''.join(f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="M{f(a)} L{f(b)}"/>\n' for i,a,b in l)
    o=re.sub(rf'(<g id="{g}"[^>]*>\n.*?)(</g>)',lambda m:m[1]+s+m[2],o,count=1,flags=re.S)
open('out/decor.svg','w').write(o); print(len(t))
