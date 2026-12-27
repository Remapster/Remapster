s=open('scratch/build.py').read()
s=s.replace("led=P(","""import math
def soft(w):
    o=[w[0]]
    for a,b,c in zip(w,w[1:],w[2:]):
        l1=math.dist(a,b);l2=math.dist(b,c)
        t=abs((math.degrees(math.atan2(c[1]-b[1],c[0]-b[0])-math.atan2(b[1]-a[1],b[0]-a[0]))+180)%360-180)
        if min(l1,l2)>9 and t>28 and not(1340<b[0]<1402 and 1100<b[1]<1142):
            d=min(6,.33*min(l1,l2))
            for q,l in((a,l1),(c,l2)): o.append((round(b[0]+(q[0]-b[0])*d/l),round(b[1]+(q[1]-b[1])*d/l)))
        else: o.append(b)
    return o+[w[-1]]
W={k:soft(w) for k,w in W.items()}
led=P(""",1)
s=s.replace("1234,1193 1234,1175","1248,1193 1248,1175").replace("1577,1132 1559,1132","1577,1120 1559,1120").replace("780,1065 780,1047","782,1065 782,1047")
open('scratch/build.py','w').write(s)
