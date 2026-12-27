import re,math
# r1: fans paired evenly along the inner and the outer wall
def along(pts,n):
    seg=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; T=sum(seg); out=[]
    for i in range(n+1):
        t=T*i/n
        for k,s in enumerate(seg):
            if t<=s+1e-6 or k==len(seg)-1:
                a,b=pts[k],pts[k+1]; out.append((a[0]+(b[0]-a[0])*t/s,a[1]+(b[1]-a[1])*t/s)); break
            t-=s
    return out
def fan(inner,outer,n):
    r=[]
    for a,b in zip(along(inner,n),along(outer,n)):
        d=math.dist(a,b); u=((b[0]-a[0])/d,(b[1]-a[1])/d)
        r.append(tuple(round(c) for c in(a[0]+u[0],a[1]+u[1],b[0]-.5*u[0],b[1]-.5*u[1])))
    return r
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 17
Y=1218
S=fan([(1044,Y),(1044,1248),(1052,1258),(1086,1258)],[(1004,Y),(1004,1270),(1030,1301),(1086,1301)],N)
S+=fan([(1090,1258),(1124,1258),(1132,1248),(1132,Y)],[(1090,1301),(1143,1301),(1172,1275),(1172,Y)],N)
def pd(p,a,b):
    t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/math.dist(a,b)**2))
    return math.dist(p,(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
for i,(p,q) in enumerate(zip(S,S[1:])):
    print(i+1,p,'inner gap %.1f  middle %.1f'%(min(pd(p[:2],q[:2],q[2:]),pd(q[:2],p[:2],p[2:])),pd(((p[0]+p[2])/2,(p[1]+p[3])/2),q[:2],q[2:])))
els='\n'.join('<path id="stairs-ramp-%d" class="rm-s-stair" data-layer="stairs" d="M%d,%d L%d,%d"/>'%((i+1,)+s) for i,s in enumerate(S))
f='out/decor.svg'; s=open(f).read()
s=re.sub(r'<path id="stairs-ramp-[^>]*/>\n','',s)
s=s.replace('data-name="Halls and ramp">\n','data-name="Halls and ramp">\n'+els+'\n')
open(f,'w').write(s); print(len(S))
