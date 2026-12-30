import re,math
K=.3; AX,AY=44,21
M=[('f8',817,994,90),('g9',871,1100,0),('h7',1039,915,-90),('h8',1041,996,90),('i8',1168,963,90),('h9',1080,1197,180),('i10',1168,1219,90),('g10-west',857,1228,180),('g10-east',870,1323,0),('h10',984,1324,180),('h11',1041,1348,90)]
sh=[(27.7,19.6),(27.7,22.2),(40,19.2),(40,22.6),(54,11.4),(66,18.6),(78,25.9),(64,29.2),(50.5,32.4),(60,20.1)]
d=open('drawing.svg').read()
segs=[]
for p in re.findall(r'<path [^>]*>',d):
    i=re.search(r'id="([^"]+)"',p); m=re.search(r' d="([^"]+)"',p)
    if not i or 'wall' not in i[1] or not m: continue
    w=1 if 'trail' in p else 1.5
    for sub in m[1].split('M')[1:]:
        q=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        segs+=[(a,b,w,i[1]) for a,b in zip(q,q[1:])]
def ds(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];l=vx*vx+vy*vy or 1
    t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/l)); return math.hypot(p[0]-a[0]-t*vx,p[1]-a[1]-t*vy)
def clear(x,y,a,near,f=1):
    r=math.radians(a);c,s=math.cos(r),math.sin(r);best=(99,'')
    for u,v in sh:
        X,Y=(u-AX)*K,(v-AY)*K*f; P=(x+X*c-Y*s,y+X*s+Y*c)
        for A,B,w,i in near: best=min(best,(ds(P,A,B)-w,i))
    return best
out=[]
for n,x,y,a in M:
    near=[s for s in segs if min(math.hypot(q[0]-x,q[1]-y) for q in s[:2])<60]
    b=None
    for dx in (-2,-1,0,1,2):
        for dy in (-2,-1,0,1,2):
            for da in range(-12,13,3):
                for fl in (1,-1):
                    c=clear(x+dx,y+dy,a+da,near,fl)
                    sc=min(c[0],2)-.04*math.hypot(dx,dy)-.006*abs(da)
                    if b is None or sc>b[0]: b=(sc,c,x+dx,y+dy,a+da,fl)
    _,c,X,Y,A2,fl=b
    print(n,'given',(x,y),'->',(X,Y),A2,fl,'%.1f'%c[0],c[1])
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    tr=([f'rotate({A2} {X} {Y})'] if A2 else [])+([f'translate(0 {2*Y}) scale(1 -1)'] if fl<0 else [])
    out.append((n,X,Y,f'<use id="one-way.cave-{n}" href="#rm-one-way" data-layer="decorations" x="{f(X-AX*K)}" y="{f(Y-AY*K)}" width="33.6" height="12"'+(f' transform="{" ".join(tr)}"' if tr else '')+'/>'))
AREA=dict(f8='west-field',g9='southwest-north-field',h7='middle-cave',h8='middle-cave')
import sys
if len(sys.argv)>1:
    t=open('out/decor.svg').read()
    t=re.sub(r'<use id="one-way\.cave-[^>]*>\n','',t)
    t=re.sub(r'<use id="ice\.4"[^>]*>\n','',t)
    # area of the cave the arrow leaves: nearest covered floor's group in drawing.svg
    groups=re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',d,re.S)
    for n,X,Y,l in out:
        r=math.radians(dict((m[0],m[3]) for m in M)[n]); P=(X-9*math.cos(r),Y-9*math.sin(r)); best=(99,'')
        for g,body in groups:
            for q in re.findall(r'<path [^>]*id="wall[^>]*rm-s-trail[^>]*d="([^"]+)"',body):
                pts=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',q)]
                for A,B in zip(pts,pts[1:]): best=min(best,(ds(P,A,B),g))
        print(n,best); g=best[1]
        t,k=re.subn(rf'(<g id="{g}" [^>]*>\n)',lambda m:m[1]+l+'\n',t); assert k==1,g
    ice='<use id="ice.4" data-layer="landmarks" href="#rm-crystal" x="1348" y="910" width="18" height="28.8" transform="translate(2714 0) scale(-1 1)"/>\n'
    t=t.replace('<use id="one-way.north"',ice+'<use id="one-way.north"')
    open('out/decor.svg','w').write(t)
