import math,re,subprocess
d=open("drawing.svg").read()
def poly(i):
    s=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
    return [tuple(map(float,p.split(","))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)]
# outer ring: the wall, closed straight across the foot passage at x 1076
outer=[p for p in poly("wall-tb3560") if p[0]<1088]; inner=poly("wall-t69881")
cx=cy=1024
def hit(P,a):
    ux,uy=math.cos(a),math.sin(a); r=[]
    for (x1,y1),(x2,y2) in zip(P,P[1:]+P[:1]):
        ex,ey=x2-x1,y2-y1; det=ux*-ey+uy*ex
        if abs(det)<1e-9: continue
        wx,wy=x1-cx,y1-cy
        t=(wx*-ey+wy*ex)/det; s=(ux*wy-uy*wx)/det
        if t>0 and -1e-9<=s<=1+1e-9: r.append(t)
    return max(r)
N=40; out=[]
for k in range(N):
    a=math.radians(360/N*(k+.5)); r0,r1=hit(inner,a),hit(outer,a)
    p=[round(cx+r0*math.cos(a)),round(cy+r0*math.sin(a)),round(cx+r1*math.cos(a)),round(cy+r1*math.sin(a))]
    out.append("M%d,%d L%d,%d"%tuple(p))
stairs='<path id="stairs-spiral" class="rm-s-stair" data-layer="stairs" d="%s"/>'%" ".join(out)
q=[(240,-438,353),(312,-381,57),(338,-338,60),(381,-312,60),(438,-240,57)]
pts=[]
for k in range(4):
    for x,y,R in q:
        for _ in range(k): x,y=-y,x
        pts.append((x+cx,y+cy,R))
s="M%d,%d"%pts[0][:2]
for x,y,R in pts[1:]+pts[:1]: s+=" A%d,%d 0 0 1 %d,%d"%(R,R,x,y)
outline='<path id="tower-outline" data-layer="landmarks" class="rm-s-decoration" data-unreached="1" d="%s Z"/>'%s
for g,e in (("spiral-ramp",stairs),("spiral-ramp",outline)):
    r=subprocess.run(["./mgpy","svgq.py","add",g,e],capture_output=True,text=True); print(r.stdout[-400:],r.stderr[-600:])
