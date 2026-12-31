import re,math
D=open('drawing.svg').read(); C=open('decor.svg').read()
L=[]
for i,d in re.findall(r'<path id="((?:ledge|wall)[^"]*)"[^>]* d="([^"]*)"',D):
    p=[tuple(map(float,a)) for a in re.findall(r'([\d.]+),([\d.]+)',d)]
    L.append((i,p))
def sd(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/((vx*vx+vy*vy) or 1)))
    return math.hypot(p[0]-a[0]-t*vx,p[1]-a[1]-t*vy)
for m in re.findall(r'<rect id="(cage[^"]*)"[^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',C):
    x,y,w,h=map(float,m[1:]); o=1.25
    P=[(x-o+(w+2*o)*i/10,y-o+(h+2*o)*j/10) for i in range(11) for j in range(11) if i in(0,10) or j in(0,10)]
    r=min((min(sd(q,p[k],p[k+1]) for q in P for k in range(len(p)-1))-1.5,i) for i,p in L)
    print(m[0],x,y,w,h,'gap %.1f'%r[0],r[1])
