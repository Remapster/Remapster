import re,math
# middle of the machine, direction of the opening (towards the arm)
R={'north-hall':(890,576,1,0),'west-hall':(512,1094,0,-1),'east-hall':(1536,826,0,1),'south-west-hall':(902,1536,-1,0),'south-east-hall':(1414,1536,-1,0)}
s=open('out/decor.svg').read(); dr=open('drawing.svg').read()
for g,(x,y,c,n) in R.items():
    Q=lambda i,j:(x+i*c-j*n, y+i*n+j*c)
    P=lambda i,j:'%g %g'%Q(i,j)
    d=f'M{P(5,-3.5)} A6 6 0 1 0 {P(5,3.5)} M{P(-6,0)} L{P(-10,0)} M{P(3,-5)} L{P(5,-8)} M{P(3,5)} L{P(5,8)}'
    s,k=re.subn(rf'(id="{g}\.arm-ring"[^>]* d=")[^"]*',lambda m:m[1]+d,s); assert k==1
    w=re.search(rf'<g id="{g}".*?data-layer="walls"[^>]* d="([^"]*)"',dr,re.S)[1]
    v=[tuple(map(float,p)) for p in re.findall(r'([\d.]+) ([\d.]+)',w)]
    def dist(p):
        o=[]
        for a,b in zip(v,v[1:]+v[:1]):
            e=(b[0]-a[0],b[1]-a[1]); t=max(0,min(1,((p[0]-a[0])*e[0]+(p[1]-a[1])*e[1])/(e[0]**2+e[1]**2)))
            o.append(math.hypot(p[0]-a[0]-t*e[0],p[1]-a[1]-t*e[1]))
        return round(min(o),2)
    print(g,[dist(Q(*e)) for e in((-10,0),(5,-8),(5,8))])
open('out/decor.svg','w').write(s)
