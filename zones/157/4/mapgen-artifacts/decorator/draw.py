import math,re
C=1024
# tower outline: corners of one quarter (dx,dy up), radius of the arc that leads to each next one
q=[(240,436),(313,380),(338,338),(380,313),(436,240)]
rs=[57,55,55,57]
pts=[];rad=[]
for k in range(4):
    for i,(x,y) in enumerate(q):
        for _ in range(k): x,y=y,-x
        pts.append((C+x,C-y)); rad.append(rs[i] if i<4 else 348)
d="M%d,%d"%pts[0]
for i in range(len(pts)):
    x,y=pts[(i+1)%len(pts)]; d+=" A%d,%d 0 0 1 %d,%d"%(rad[i],rad[i],x,y)
tower='<path id="tower-outline" data-layer="landmarks" class="rm-s-decoration" data-unreached="1" d="%s Z"/>'%d
def line(i,a,b): return '<path id="%s" data-layer="stairs" class="rm-s-stair" d="M%.1f,%.1f L%.1f,%.1f"/>'%(i,*a,*b)
# winding stair, clockwise from south; the wall at y 832 ends it
hall=[]
N=36
for i in range(N):
    a=math.radians(180+270*i/N); s,c=math.sin(a),-math.cos(a)
    hall.append(line("stair-hall-%d"%(i+1),(1216+20.5*s,832+20.5*c),(1216+54.5*s,832+54.5*c)))
def flight(name,a0,a1,b0,b1):
    # a0-a1, b0-b1: the two sides of the steps, foot to top
    out=[]
    for i in range(4):
        t=i/3; p=[a0[j]+(a1[j]-a0[j])*t for j in (0,1)]; r=[b0[j]+(b1[j]-b0[j])*t for j in (0,1)]
        L=math.dist(p,r); u=[(r[j]-p[j])/L*1.5 for j in (0,1)]
        out.append(line(name+"-step-%d"%(i+1),(p[0]+u[0],p[1]+u[1]),(r[0]-u[0],r[1]-u[1])))
    return out
g={"fourth-floor":[tower],"stair-hall":hall,
"platform-nw":flight("nw",(829,826),(839,816),(838,835),(848,825)),
"platform-e":flight("e",(1277,1030),(1287,1040),(1286,1021),(1296,1031)),
"platform-sw":flight("sw",(835,1222),(825,1232),(826,1213),(816,1223))}
s=re.sub(r"<path [^>]*/>\n","",open("decor.svg").read())  # the placed file holds the last round
for k,v in g.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m[1]+"\n".join(v)+"\n",s); assert n==1
open("out/decor.svg","w").write(s)
