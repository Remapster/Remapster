import math,re
P=lambda p:f"{p[0]},{p[1]}"
def arc(a,m,b,r=None):
    (x1,y1),(x2,y2),(x3,y3)=a,m,b
    d=2*(x1*(y2-y3)+x2*(y3-y1)+x3*(y1-y2))
    ux=((x1*x1+y1*y1)*(y2-y3)+(x2*x2+y2*y2)*(y3-y1)+(x3*x3+y3*y3)*(y1-y2))/d
    uy=((x1*x1+y1*y1)*(x3-x2)+(x2*x2+y2*y2)*(x1-x3)+(x3*x3+y3*y3)*(x2-x1))/d
    r=math.hypot(x1-ux,y1-uy)
    cr=(x2-x1)*(y3-y1)-(y2-y1)*(x3-x1); sw=1 if cr>0 else 0
    t=lambda p:math.atan2(p[1]-uy,p[0]-ux)
    span=(t(b)-t(a))%(2*math.pi) if sw else (t(a)-t(b))%(2*math.pi)
    n=max(1,math.ceil(math.degrees(span)/STEP)); q=span/n*(1 if sw else -1); o=[]
    pt=lambda k:(round(ux+r*math.cos(t(a)+q*k)),round(uy+r*math.sin(t(a)+q*k)))
    return " ".join(f"A{round(r)},{round(r)} 0 0 {sw} {P(b if k==n else pt(k))}" for k in range(1,n+1))
STEP=45
def path(start,*segs):
    """segs: ('L',p) or (m,b)"""
    d="M"+P(start);c=start
    for s in segs:
        if s[0]=='L': d+=" L"+P(s[1])
        else: d+=" "+arc(c,s[0],s[1])
        c=s[1]
    return d
def rev(start,*segs):
    pts=[start]+[s[1] for s in segs]; out=[]
    for i in range(len(segs)-1,-1,-1):
        s=segs[i]; out.append(('L',pts[i]) if s[0]=='L' else (s[0],pts[i]))
    return pts[-1],out
L='L'
mx=lambda p:(2048-p[0],p[1])
# hall, clockwise
V=(1088,908)
upper=[(830,777),(L,(855,772)),((896,746),(938,772)),(L,(960,776)),((995,791),(1013,832)),((1031,855),(1040,879)),((1065,889),V),
 ((1111,889),(1136,879)),((1145,855),(1159,832))]
E=(1270,851)
right=[((1302,896),(1275,938)),(L,(1271,960)),((1256,998),(1216,1013)),((1194,1031),(1168,1040)),((1160,1065),(1142,1088)),((1126,1126),(1088,1142)),(L,(1068,1147))]
S=((1024,1174),(980,1147))
a,b=rev(E,*right)
left=[(L if s[0]==L else mx(s[0]),mx(s[1])) for s in b]
# left runs mx(1068,1147) -> mx(E)=(778,851)
lower=[E]+right+[S]+left
q=40 # 57*sin45
NW,NE,SE,SW=(832,832),(1216,832),(1216,1216),(832,1216)
def at(c,r,deg): return (round(c[0]+r*math.cos(math.radians(deg))),round(c[1]+r*math.sin(math.radians(deg))))
R=57;I=19
scurve=[(830,777),((825,795),(836,813)),((850,826),(832,851)),((819,846),(813,832))]
nwout=[(775,832),((792,872),(832,889))]
ring=lambda c,r,a,m,b:[at(c,r,a),(at(c,r,m),at(c,r,b))]
neout=[(1159,832),((1256,792),(1216,889))]
nein=ring(NE,I,180,315,90)
# centre block
c0,c1=974,1074
block=path((c0,c0),((1024,964),(c1,c0)),((1084,1024),(c1,c1)),((1024,1084),(c0,c1)),((964,1024),(c0,c0)))+" Z"
hall_floor=path(upper[0],*upper[1:],neout[1][0:0] or ((1210,775),E),*right,S,*left,((775,842),(775,832)),(L,(813,832)),*[(s) for s in rev(*scurve)[1]])+" Z "+block
# corridor
ct,cb=1265,1295
top=[(1174,1255),(L,(1166,ct)),(L,(1077,ct)),((1024,1225),(971,ct)),(L,(882,ct)),(L,(874,1255))]
bot=[(850,1270),(L,(874,cb)),(L,(971,cb)),((1024,1335),(1077,cb)),(L,(1174,cb)),(L,(1198,1270))]
se_all=((1256,1176),(1198,1270)) # from 1174,1255 clockwise... via W,N,E
def out(els):
    s=open('out/drawing.svg').read(); h=s[:s.index('</defs>')+7]
    o=h
    for gid,name,ps in els:
        o+=f'\n<g id="{gid}" data-name="{name}">\n'+"\n".join(ps)+'\n</g>'
    open('out/drawing.svg','w').write(o+'\n</svg>\n')
w=lambda i,d,x='':f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{x} d="{d}"/>'
f=lambda i,d,l='floor-L0':f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" d="{d}" fill-rule="evenodd"/>'
hole=f"M{1017},{1280} A7,7 0 1 1 1031,1280 A7,7 0 1 1 1017,1280 Z"
def sector(c,a,b,ccw):  # way past: from angle a to b
    o1,o2=at(c,R,a),at(c,R,b);i1,i2=at(c,I,a),at(c,I,b);sw=0 if ccw else 1
    return f"M{P(i1)} L{P(o1)} A{R},{R} 0 0 {sw} {P(o2)} L{P(i2)} A{I},{I} 0 0 {1-sw} {P(i1)} Z"
south_floor=path(top[0],*top[1:],((792,1176),(850,1270)),*bot[1:],((1256,1176),(1174,1255)))+" Z "+hole
import sys
D=int(sys.argv[1]) if len(sys.argv)>1 else 34
els=[
("hall","Hall",[f("floor-1",hall_floor),w("wall-t8bb85",path(*upper)),w("wall-ta3d3f",path(*lower)),w("wall-t01488",block)]),
("stair-northwest","Northwest stair",[f("floor-2",path((775,832),((792,792),(830,777)),((825,795),(836,813)),((819,818),(813,832)))+" Z","context"),
  w("wall-tc7a18",path(*nwout)),w("wall-1",path(*scurve))]),
("stair-northeast","Northeast stair",[w("wall-tc1872",path(*neout)),w("wall-t391de",path(*nein)),w("ledge-1","M1159,832 L1197,832")]),
("corridor","South corridor",[f("floor-4",south_floor),w("wall-t3a075",path(*top)),w("wall-t565c0",path(*bot)),w("wall-t75072",hole,' data-hole="1"')]),
("stair-southeast","Southeast stair",[w("wall-t2f759",path(top[0],((1256,1176),bot[-1][1]))),w("wall-t336f2",path(*ring(SE,I,180,315,90))),w("ledge-2","M1159,1216 L1197,1216")]),
("stair-southwest","Southwest stair",[w("wall-t0fd88",path((874,1255),((792,1176),(850,1270)))),w("wall-tfeb5c",path(*ring(SW,I,0,225,90))),w("ledge-3","M832,1235 L832,1273")]),
]
out(els)
