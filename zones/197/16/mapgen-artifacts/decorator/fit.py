import re,math,itertools
d=open('drawing.svg').read()
segs=[];led={}
for i,p in re.findall(r'<path id="((?:wall|ledge)-[^"]+)"[^>]* d="([^"]+)"',d):
    pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    if i.startswith('ledge'): led[i]=pts
    else: segs+=list(zip(pts,pts[1:]))
def dist(p,s):
    (ax,ay),(bx,by)=s;dx,dy=bx-ax,by-ay;t=max(0,min(1,((p[0]-ax)*dx+(p[1]-ay)*dy)/((dx*dx+dy*dy)or 1)))
    return math.hypot(p[0]-ax-t*dx,p[1]-ay-t*dy)
def cr(a,b,c,e):
    f=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return f(a,b,c)*f(a,b,e)<0 and f(c,e,a)*f(c,e,b)<0
shaft=[(8,26),(20.8,22.9),(33.5,20.7),(46.5,19.3),(59.5,18.8),(72.7,19.2),(83,20)]
head=[(104,24),(80,9.5),(76.5,30.5)]
def near(p,ss): return min(dist(p,s) for s in ss)
for name,l in [('north','ledge-2'),('west','ledge-1'),('south','ledge-3')]:
  L=led[l];c=L[len(L)//2];S=[s for s in segs if min(math.dist(c,s[0]),math.dist(c,s[1]))<130]
  LS=list(zip(L,L[1:]))
  for k in (1,.9):
   for fl in (1,-1):
    res=[]
    for x in range(int(c[0])-26,int(c[0])+27,2):
     for y in range(int(c[1])-26,int(c[1])+27,2):
      for a in range(90 if name!='south' else 180,181 if name!='south' else 281,6):
        r=math.radians(a);co,si=math.cos(r),math.sin(r)
        T=lambda p:(x+k*((p[0]-44)*co-fl*(p[1]-21)*si),y+k*((p[0]-44)*si+fl*(p[1]-21)*co))
        sh=[T(p) for p in shaft];hd=[T(p) for p in head]
        ledx=[j for j in range(6) if any(cr(sh[j],sh[j+1],*s) for s in LS)]
        if not ledx: continue
        cross=sum(cr(sh[j],sh[j+1],*s) for j in range(6) for s in S)
        cross+=sum(cr(hd[j],hd[(j+1)%3],*s) for j in range(3) for s in S)
        hc=min(near(p,S) for p in hd); hl=min(near(p,LS) for p in hd); sc=min(near(p,S) for p in sh)
        res.append((-cross+min(hc,8)/8+min(sc,4)/4+min(hl,6)/6,cross,round(hc,1),round(sc,1),round(hl,1),x,y,a,ledx))
    res.sort(reverse=True);print(name,k,fl,res[:3])
