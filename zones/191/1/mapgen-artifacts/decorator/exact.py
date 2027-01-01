import re,sys,math
src=open('scratch/clear.py').read().split("def near")[0]; exec(src)
from shapely.ops import unary_union
def flat(d):
    out=[];c=[]
    t=re.findall(r'[MLQZ]|-?[\d.]+',d);i=0;cmd=''
    while i<len(t):
        if t[i].isalpha():
            cmd=t[i];i+=1
            if cmd=='Z':continue
        if cmd=='Q':
            a,b,x,y=map(float,t[i:i+4]);i+=4;px,py=c[-1]
            for k in range(1,9):
                u=k/8;c.append(((1-u)**2*px+2*u*(1-u)*a+u*u*x,(1-u)**2*py+2*u*(1-u)*b+u*u*y))
        else: c.append((float(t[i]),float(t[i+1])));i+=2
    return Polygon(c)
def sten(n):
    s=open(f'style/stencils/{n}.svg').read().split('<symbol')[1]
    return unary_union([flat(m).buffer(0) for m in re.findall(r'<path class="rm-f-one_way" d="([^"]+)"',s)])
A={'two':sten('two-way'),'one':sten('one-way')}
def place(k,x,y,w,a,cx,cy):
    g=affinity.scale(A[k],w/112,w/112,origin=(0,0)); g=affinity.translate(g,x,y); return affinity.rotate(g,a,origin=(cx,cy))
def gey(x,y):
    K=.45; top=Polygon([(5,10.6),(8,6),(16,3.4),(24,6),(27.5,10.6),(26.4,17.4),(19.6,18),(18.4,28),(27.5,31.6),(16,35.2),(4.5,31.6),(13.6,28),(12.4,18),(5.6,17.4),(4.3,14)]).buffer(1)
    return affinity.translate(affinity.scale(top,K,K,origin=(0,0)),x,y)
def dist(g,skip=()): return sorted((round(g.distance(l)-1.5,1),i) for i,l in W.items() if i not in skip)[:4]
