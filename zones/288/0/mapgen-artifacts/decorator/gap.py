import re
D=open("drawing.svg").read(); s=open("out/decor.svg").read()
T={int(i):(int(x)+7,int(b)) for i,x,b in re.findall(r'id="trunk-(\d+)"[^>]* d="M(\d+),(\d+) ',s)}
segs=[]
for d in re.findall(r'class="rm-s-wall"[^>]* d="([^"]*)"',D):
    P=[tuple(map(float,p.split(","))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
    if 'Z' in d:P.append(P[0])
    segs+=list(zip(P,P[1:]))
for i in (2,5,6,9,15,18,26,28,34,36,37):
    x,b=T[i]; c={}
    for dx in(-3,0,3):
        c[dx]=sorted({round(p[1]+(x+dx-p[0])*(q[1]-p[1])/(q[0]-p[0])) for p,q in segs if p[0]!=q[0] and min(p[0],q[0])<=x+dx<=max(p[0],q[0])and b-70<p[1]+(x+dx-p[0])*(q[1]-p[1])/(q[0]-p[0])<b+3},reverse=True)
    print(i,(x,b),"walls",c,"trunks",[(j,t) for j,t in T.items() if j!=i and abs(t[0]-x)<14 and b-70<t[1]<b])
