import re
s=open("out/drawing.svg").read()
P={i:[tuple(map(int,p)) for p in re.findall(r"(-?\d+),(-?\d+)",re.search(r'id="wall-%d"[^>]* d="([^"]*)"'%i,s)[1])] for i in (3,4,8,9,11)}
a=P[3]
for i,q in P.items():
  for r in range(4):
    f=lambda x,y,r=r:[(x,y),(-y,x),(-x,-y),(y,-x)][r]
    d={(u-f(x,y)[0],v-f(x,y)[1]) for (x,y),(u,v) in zip(a,q)}
    if len(d)==1: print(i,len(q),"quarter turns",r,"shift",d)
