import re,math,json
d=open('drawing.svg').read()
def path(i):
    s=re.search('id="%s"[^>]* d="([^"]*)"'%i,d).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s.replace('M','').replace('L',''))]
w=path('wall-tb7da6')
def hits(p,v):
    # distances along +/-v from p to the nearest wall
    out=[]
    for a,b in zip(w,w[1:]):
        ex,ey=b[0]-a[0],b[1]-a[1]; den=v[0]*ey-v[1]*ex
        if abs(den)<1e-9: continue
        ax,ay=a[0]-p[0],a[1]-p[1]
        t=(ax*ey-ay*ex)/den; u=(ax*v[1]-ay*v[0])/den
        if 0<=u<=1: out.append(t)
    return max(t for t in out if t<0),min(t for t in out if t>0)
L=[]
for y in (1218,1223,1229,1234): L.append(((1022,y),(1,0)))
def fan(P,a0,a1,r,n):
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); v=(math.cos(a),math.sin(a))
        L.append(((P[0]+r*v[0],P[1]+r*v[1]),v))
fan((1070,1240),180,90,46,12)
for x in (1075,1080,1085,1091,1096,1101): L.append(((x,1280),(0,1)))
fan((1106,1240),90,0,46,12)
for y in (1235,1229,1224,1218): L.append(((1152,y),(1,0)))
seg=[]
for p,v in L:
    a,b=hits(p,v); a+=2;b-=2
    seg.append('M%d,%d L%d,%d'%tuple(round(c) for c in(p[0]+a*v[0],p[1]+a*v[1],p[0]+b*v[0],p[1]+b*v[1])))
els='\n'.join('<path id="stairs-ramp-%d" class="rm-s-stair" data-layer="stairs" d="%s"/>'%(i+1,s) for i,s in enumerate(seg))
f='out/decor.svg'; s=open(f).read()
s=re.sub(r'<path id="stairs-ramp-[^>]*/>\n','',s)
s=s.replace('data-name="Halls and ramp">\n','data-name="Halls and ramp">\n'+els+'\n')
open(f,'w').write(s); print(len(seg)); print(els)
