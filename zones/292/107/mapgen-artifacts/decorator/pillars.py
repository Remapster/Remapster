import math,json
P=[("n-west","broken",906,419),("n-east","whole",1147,421),("e-north","whole",1627,901),("e-south","whole",1628,1140),
("ne","broken",1535,680),("se-east","whole",1538,1364),("se-south","broken",1364,1538),("s-east","stump",1141,1629),
("sw","whole",510,1364),("w-south","whole",420,1140),("w-north","whole",421,901),("nw","whole",514,681)]
def octa(x,y,r,a):
    return [(round(x+r*math.cos(math.radians(a+22.5+45*k))),round(y+r*math.sin(math.radians(a+22.5+45*k)))) for k in range(8)]
d=lambda p,z=" Z":"M"+" ".join(f"{a},{b}" for a,b in p)+z
out=[]
for n,kind,x,y in P:
    a=math.degrees(math.atan2(y-1024,x-1024))
    base=octa(x,y,21,a)
    dd=d(base)
    if kind=="whole": dd+=" "+d(octa(x,y,12,a))
    if kind=="broken":
        # jagged break from one corner to the opposite one
        p,q=base[2],base[6]; ux,uy=q[0]-p[0],q[1]-p[1]; L=math.hypot(ux,uy); nx,ny=-uy/L,ux/L
        z=[p]+[(round(p[0]+ux*t+nx*s),round(p[1]+uy*t+ny*s)) for t,s in((.3,6),(.5,-4),(.72,5))]+[q]
        dd+=" "+d(z,"")
    out.append(f'<path id="pillar-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{dd}"/>')
s=open("out/decor.svg").read()
i=s.index('<g id="plinths"'); j=s.index("</g>",i); k=s.index(">",i)+1
s=s[:k]+"\n"+"\n".join(out)+"\n"+s[j:]
open("out/decor.svg","w").write(s)
