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
    if a>=90: return 54
    if a<=math.degrees(math.atan2(49,18)): return hit(a,(35,49),(18,49))
    return hit(a,(18,49),(0,54))
A=[i*7.5 for i in range(23)]
B=[-i*7.5 for i in range(36)]
def add(area,p,ls):
    xml=f'<g id="{p}" data-layer="stairs">'+"".join(l.format(p=p.replace("flight","tread")) for l in ls)+"</g>"
    r=subprocess.run(["./mgpy","svgq.py","add",area,xml],capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-500:])
add("stairs-up","flight-up",flight(1216,1216,19,lambda a:54,B,1))
