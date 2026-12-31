import json,sys
d=json.load(open('walkable.geojson'))['features'][0]['geometry']['coordinates']
print(len(d),[len(r) for r in d])
def pip(x,y):
    c=False
    for r in d:
        for (a,b),(e,f) in zip(r,r[1:]):
            if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
    return c
# flood without squeezing: 1 px grid, y 1520-1660
W=range(880,1262);H=range(1500,1662)
g=[[pip(x+.03,y+.03) for x in W] for y in H]
for j in range(0,len(H),3): print(H[j],''.join('#' if g[j][i] else '.' for i in range(0,len(W),3)))
for name,dy in(('4-neighbour',1),):
    s=[(1100-880,1600-1500)];seen=set(s)
    while s:
        i,j=s.pop()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            p=(i+a,j+b)
            if 0<=p[0]<len(W) and 0<=p[1]<len(H) and g[p[1]][p[0]] and p not in seen: seen.add(p);s.append(p)
    for t in((960,1610),(1066,1640),(1130,1630),(1200,1605),(920,1585),(1220,1600)):
        print(t,pip(*t),(t[0]-880,t[1]-1500) in seen)
    links=[(x+880,1500+y) for x,y in seen if y+1500>1600]
    print('reached px',len(seen),'walkable px',sum(map(sum,g)))
print('--- along wall-4: is there unbroken floor from 14 px north to 14 px south?')
import math
P=[(1243,1546),(1241,1574),(1222,1583),(1200,1597),(1176,1608),(1142,1613),(1106,1618),(1086,1626),(1057,1626),(1036,1610),(1012,1599),(983,1599),(966,1586),(940,1564),(922,1549),(904,1541)]
out=[]
for (a,b),(e,f) in zip(P,P[1:]):
    L=math.hypot(e-a,f-b);n=max(1,int(L//4))
    for k in range(n):
        x=a+(e-a)*k/n;y=b+(f-b)*k/n;nx,ny=-(f-b)/L,(e-a)/L
        out.append((round(x),round(y),all(pip(x+nx*t+.03,y+ny*t+.03) for t in range(-14,15))))
print(sum(o[2] for o in out),'of',len(out));print([o[:2] for o in out if o[2]])
