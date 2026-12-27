import math,subprocess
def fmt(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def flight(cx,cy,r0,outer,angs,sy):
    out=[]
    for i,a in enumerate(angs):
        t=math.radians(a); c,s=math.cos(t),math.sin(t); r1=outer(a)
        out.append(f'<line id="{{p}}-{i+1}" class="rm-s-stair" x1="{fmt(cx+r0*c)}" y1="{fmt(cy+sy*r0*s)}" x2="{fmt(cx+r1*c)}" y2="{fmt(cy+sy*r1*s)}"/>')
    return out
def hit(a,p,q):  # ray from the centre against the line p-q
    t=math.radians(a); c,s=math.cos(t),math.sin(t)
    dx,dy=q[0]-p[0],q[1]-p[1]
    return (p[0]*dy-p[1]*dx)/(c*dy-s*dx)
def down(a):  # ledge-1 seen from the stair's centre
    if a<=62.9*0+math.degrees(math.atan2(49,35)): return 60
    if a<=math.degrees(math.atan2(49,18)): return hit(a,(35,49),(18,49))
    return hit(a,(18,49),(0,54))
A=[i*7.5 for i in range(12)]
B=[-i*7.5 for i in range(36)]
def add(area,p,ls):
    xml=f'<g id="{p}" data-layer="stairs">'+"".join(l.format(p=p.replace("flight","tread")) for l in ls)+"</g>"
    r=subprocess.run(["./mgpy","svgq.py","add",area,xml],capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-500:])
add("stairs-down-north","flight-north",flight(704,832,19,down,A,1))
add("stairs-down-south","flight-south",flight(704,1216,19,down,A,-1))
add("stairs-up","flight-up",flight(1216,1216,19,lambda a:54,B,1))
# tower outline, traced from the game map; mirrored about x=1023, y=1018.5
nw=[(586,779),(644,706),(685,683),(712,640),(784,582)]
mx=lambda p:(2046-p[0],p[1]); my=lambda p:(p[0],2037-p[1])
seq=[nw,[mx(p) for p in nw[::-1]],[my(mx(p)) for p in nw],[my(p) for p in nw[::-1]]]
d=f"M{nw[0][0]},{nw[0][1]}"
for k,q in enumerate(seq):
    if k: d+=f" A344 344 0 0 1 {q[0][0]},{q[0][1]}"
    for p in q[1:]: d+=f" A54 54 0 0 1 {p[0]},{p[1]}"
d+=" A344 344 0 0 1 586,779 Z"
r=subprocess.run(["./mgpy","svgq.py","add","main-floor",f'<path id="tower-outline" class="rm-s-slope" data-layer="decorations" d="{d}"/>'],capture_output=True,text=True);print(r.stdout,r.stderr)
