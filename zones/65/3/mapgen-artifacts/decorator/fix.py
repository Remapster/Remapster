import re
p='out/decor.svg'; s=open(p).read()
def inset(d,k=1.2):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    n=len(pts); a=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n))
    if a<0: pts.reverse()
    import math
    L=[]
    for i in range(n):
        (x1,y1),(x2,y2)=pts[i],pts[(i+1)%n]; l=math.hypot(x2-x1,y2-y1)
        L.append((x1-(y2-y1)/l*k,y1+(x2-x1)/l*k,(x2-x1)/l,(y2-y1)/l))
    out=[]
    for i in range(n):
        a,b=L[i-1],L[i]; c=a[2]*b[3]-a[3]*b[2]
        if abs(c)<.05: out.append((b[0],b[1])); continue
        t=((b[0]-a[0])*b[3]-(b[1]-a[1])*b[2])/c
        out.append((a[0]+t*a[2],a[1]+t*a[3]))
    return 'M'+' L'.join('%.1f,%.1f'%q for q in out)+' Z'
def f(m):
    t=m.group(0); d=re.search(r' d="([^"]+)"',t).group(1); return t.replace(d,inset(d))
s=re.sub(r'<path id="house-[^>]*>',f,s)
s=s.replace('M646,989 L646,995 M650,989 L650,995 M654,989 L654,995','M648,989 L648,995 M652,989 L652,995 M656,989 L656,995')
s=s.replace('x="1302" y="1098"','x="1303" y="1106"').replace('rotate(90 1346 1119)','rotate(90 1347 1127)')
open(p,'w').write(s)
