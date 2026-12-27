s=open("scratch/build.py").read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("binary_opening(N.binary_closing(mud,iterations=4),iterations=2)","binary_opening(N.binary_closing(mud,iterations=7),iterations=6)")
r("rnd(q,.9)","rnd(q,1.2)")
a=s.index("rooms={};openings=[]");b=s.index("# --- stairs: outer")
s=s[:a]+'''rooms={}
for k,(cx,cy) in R.items():
    dx,dy=D[k][0]-cx,D[k][1]-cy
    if dx and dy:
        sx,sy=(1 if dx>0 else -1),(1 if dy>0 else -1)
        octa=[(9,4),(9,-4),(4,-9),(-4,-9),(-9,-4),(-9,4),(-4,9),(4,9)];u=(1,1)
    else:
        sx,sy=1,(1 if dy>0 else -1);e=7 if k=="_43e" else 9;f=3
        octa=[(3,e),(f+1,e),(e,4),(e,-4),(4,-e),(-4,-e),(-e,4-8),(-e,4),(-f-1,e),(-3,e)];u=(0,1)
    pt=lambda p,t:(cx+sx*(p[0]+u[0]*t),cy+sy*(p[1]+u[1]*t))
    def ray(p):
        l=LineString([pt(p,0),pt(p,40)]);h=l.intersection(MU.boundary)
        q=min(parts(h),key=lambda q:q.distance(Point(pt(p,0))));return (round(q.x),round(q.y))
    rooms[k]=[ray(octa[0])]+[pt(p,0) for p in octa]+[ray(octa[-1])]
'''+s[b:]
r('"_43e":(1312,891)','"_43e":(1312,892)')
# bank opening: between the two mouth points
r("w=w.difference(m.buffer(a.distance(b)/2+.1))","w=w.difference(m.buffer(a.distance(b)/2+.4))")
# bridge edges end on the banks
r('''g["bridges","Bridges"]+=[el("floor","floor-L1","rm-f-floor_built",P(c,True)),el("wall","walls","rm-s-wall_built",P(c[:2])),el("wall","walls","rm-s-wall_built",P(c[2:]))]''','''g["bridges","Bridges"]+=[el("floor","floor-L1","rm-f-floor_built",P(c,True))]
    for e in(c[:2],c[2:]):
        e=[near(p,5) for p in e];g["bridges","Bridges"]+=[el("wall","walls","rm-s-wall_built",P(e))]''')
open("scratch/build.py","w").write(s)
