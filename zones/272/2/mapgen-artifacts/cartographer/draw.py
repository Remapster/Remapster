"""Draws the cave: traced chains simplified, pond grottoes added, floor on the same points."""
import re,math
src=open('walls.svg').read()
T={i:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)] for i,d in re.findall(r'id="wall-t(\w+)".*? d="([^"]+)"',src)}
def dp(p,t=1.6):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]; L=math.hypot(bx-ax,by-ay)
    d=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L if L else math.hypot(x-ax,y-ay) for x,y in p[1:-1]]
    m=max(d)
    if m<=t: return [p[0],p[-1]]
    k=d.index(m)+1
    return dp(p[:k+1],t)[:-1]+dp(p[k:],t)
def seg(c,a,b): i,j=c.index(a),c.index(b); return dp(c[i:j+1])
# pond 2 (east side corner first, clockwise round the grotto to the west corner), and its shore back
G=[(986,1030),(990,1035),(996,1038),(1005,1038),(1012,1043),(1018,1051),(1019,1058),(1013,1072),(1005,1078),(986,1083),(979,1078),(968,1071),(963,1065),(962,1058),(966,1054),(972,1053),(970,1046)]
S=[(986,1030),(980,1032),(974,1038),(970,1046)]  # end, two controls of the curve, end
# pond 3, clockwise from the west corner to the south one
G3=[(970,1121),(975,1117),(979,1112),(979,1103),(984,1096),(991,1090),(998,1088),(1005,1090),(1013,1095),(1018,1103),(1023,1118),(1022,1123),(1016,1132),(1011,1141),(1005,1145),(998,1146),(994,1141),(993,1136),(987,1140)]
S3=[(970,1121),(973,1130),(979,1137),(987,1140)]
mv=lambda q,dx,dy:[(x+dx,y+dy) for x,y in q]
rot=lambda q:[(2112-x,2424-y) for x,y in q]
P={1:(mv(G,192,-128),mv(S,192,-128)),2:(G,S),3:(G3,S3),4:(mv(G,256,128),mv(S,256,128)),5:(mv(G,0,256),mv(S,0,256)),6:(rot(G3),rot(S3))}
a,b,c,e,f=T['bfdbd'],T['8422a'],T['4a0ed'],T['c597d'],T['2d060']
# chains: lists of points and pond numbers (sign: direction of G along the chain)
a=[q for q in a if q not in((1231,861),(1234,865))]
A=[(937,769),(942,774),(953,778),(957,785)]+seg(a,(952,800),(1179,902))[:-1]+[1]+seg(a,(1156,917),(1312,1097))+[(1324,1101),(1334,1108),(1334,1121),(1328,1130)]
B=[(1328,1130),(1322,1132),(1303,1130),(1293,1125)]+seg(b,(1293,1125),(1239,1140))[1:]+[4]+[(1220,1173)]+seg(b,(1220,1173),(1164,1299))[1:]+[6]+seg(b,(1126,1275),(987,1286))[:-1]+[5]+seg(b,(963,1302),(865,1327))+[(851,1322),(843,1318),(842,1303),(851,1292),(873,1294),(884,1299)]
C=dp(c[:c.index((758,1180))+1]+c[c.index((753,1200)):c.index((926,783))+1])+[(920,767),(920,752)]
D=[(920,752),(914,742),(912,732),(912,720),(925,710),(937,710),(942,719),(947,732),(943,743),(936,752),(937,769)]
E1=seg(e,(1077,806),(1056,804))
F=seg(f,(810,1135),(970,1047))[:-1]+[2]+seg(f,(986,1019),(1069,1226))[:-1]+seg(f,(1054,1222),(988,1140))[:-1]+[3]+seg(f,(964,1122),(805,1136))
F=[p for p in F if p not in((1075,1229),(1073,1231),(1073,1228))]
def expand(ch,floor):
    o=[]
    for p in ch:
        if isinstance(p,int):
            q=P[p][1 if floor else 0]
            if o and math.dist(o[-1],q[-1])<math.dist(o[-1],q[0]): q=q[::-1]
            if o and math.dist(o[-1],q[0])<2: o.pop()
            o+=q
        else:
            if o and math.dist(o[-1],p)<2: continue
            o.append(p)
    return o
CT=set()
for g_,s_ in P.values(): CT|=set(s_[1:3])
def D_(p,z=False):
    o='M%d,%d'%p[0]; i=1
    while i<len(p):
        if p[i] in CT: o+=' C%d,%d %d,%d %d,%d'%(*p[i],*p[i+1],*p[(i+2)%len(p)]); i+=3
        else: o+=' L%d,%d'%p[i]; i+=1
    return o+(' Z' if z else '')
area=lambda p:sum(x*v-u*y for (x,y),(u,v) in zip(p,p[1:]+p[:1]))
outer=[]
for ch in(A,B,C,D): outer+=expand(ch,True)[(1 if outer else 0):]
outer.pop()
loops=[outer]+[l if area(l)*area(outer)<0 else l[::-1] for l in(expand(E1,True),expand(F,True))]
r=['<g id="cave" data-name="Dho Gates">','<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="%s"/>'%' '.join(D_(l,True) for l in loops)]
for i,ch,z in(('wall-tbfdbd',A,0),('wall-t8422a',B,0),('wall-t4a0ed',C,0),('wall-t6f474',D,0),('wall-tc597d',E1,1),('wall-t2d060',F,1)):
    r.append('<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'%(i,D_(expand(ch,False),z)))
for n,(g,s) in P.items(): r.append('<path id="wall-%d" class="rm-s-water_edge" data-layer="walls" d="%s"/>'%(n,D_(s)))
r.append('</g>')
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(r)+'\n</svg>'))
print([len(l) for l in loops])
