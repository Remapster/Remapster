import re
d=open('drawing.svg').read();p='out/decor.svg';s=open(p).read()
def setuse(i,x,y,w,h,a,X,Y):
    global s
    s,n=re.subn(r'(<use id="%s"[^>]*?) x="[^>]*/>'%re.escape(i),rf'\g<1> x="{x}" y="{y}" width="{w}" height="{h}" transform="rotate({a} {X} {Y})"/>',s);assert n==1
setuse('two-way.north-east',1280,422,56,20,96,1308,432)
setuse('two-way.middle',1046,1115,56,20,28,1074,1125)
setuse('two-way.east',1167,1049,56,20,12,1195,1059)
K=.85;X,Y=809.0,1510.8
setuse('one-way.south-west',round(X-44*K,2),round(Y-21*K,2),112*K,40*K,16,X,Y)
P=lambda t:re.findall(r'-?[\d.]+,-?[\d.]+',t)
segs=set()
for n in range(108,124):
    q=P(re.search(rf'id="wall-{n}"[^>]* d="([^"]+)"',d)[1])
    for a,b in zip(q,q[1:]+q[:1]): segs|={(a,b),(b,a)}
def edge(m):
    q=P(m[2]);n=len(q);keep=[(q[i],q[(i+1)%n]) not in segs for i in range(n)]
    if all(keep): print('no rock',m[1]);return m[0]
    k0=next(i for i in range(n) if keep[i] and not keep[i-1]);out='';on=False
    for j in range(n):
        i=(k0+j)%n
        if keep[i]:
            if not on: out+=' M'+q[i]
            out+=' L'+q[(i+1)%n]
        on=keep[i]
    print(re.search('id="([^"]+)',m[1])[1],n-sum(keep),'of',n,'left to rock')
    return m[1]+out.strip()+m[3]
s=re.sub(r'(<path id="pool-edge[^>]* d=")([^"]+)("/>)',edge,s)
open(p,'w').write(s)
