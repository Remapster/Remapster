import math,subprocess,sys
def at(p,t):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])]; d=t*sum(L)
    for a,b,l in zip(p,p[1:],L):
        if d<=l+1e-9: return tuple(round(a[i]+(b[i]-a[i])*d/l) for i in (0,1))
        d-=l
    return p[-1]
T=[((881,y),(911,y)) for y in range(1218,1249,5)]
N=9
o,i=[(881,1248),(881,1268),(907,1294),(925,1294)],[(911,1248),(924,1264),(925,1264)]
T+=[(at(o,k/N),at(i,k/N)) for k in range(1,N)]
T+=[((x,1264),(x,1294)) for x in range(925,996,5)]
o,i=[(995,1294),(1015,1294),(1039,1270),(1039,1248)],[(995,1264),(996,1264),(1009,1248)]
T+=[(at(o,k/N),at(i,k/N)) for k in range(1,N)]
T+=[((1009,y),(1039,y)) for y in range(1248,1217,-5)]
d=" ".join("M%d,%d L%d,%d"%(*a,*b) for a,b in T)
subprocess.run(["./mgpy","svgq.py","add","south-stairs",f'<path id="stairs-south" data-layer="stairs" class="rm-s-stair" d="{d}"/>'],check=True)
