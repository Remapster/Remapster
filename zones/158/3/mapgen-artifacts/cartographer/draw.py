import math,re
R=57
def ix(a,b,near,r=R):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy); h=math.sqrt(r*r-d*d/4)
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    c=[(mx-dy/d*h,my+dx/d*h),(mx+dy/d*h,my-dx/d*h)]
    p=min(c,key=lambda q:math.dist(q,near)); return round(p[0]),round(p[1])
nA=(960,960);W=(928,1024);S=(1024,1120);SW=(960,1088);SE=(1088,1088);E=(1120,1024);NE=(1088,960)
L=(1088,832);N=(1152,800);C=(1216,832)
P=lambda p:f"{p[0]},{p[1]}"
A=lambda p,big=0,sw=1,r=R:f"A{r},{r} 0 {big} {sw} {P(p)}"
m=lambda p:(p[0],2048-p[1])
# hall, clockwise from the north-west corridor's north mouth to the stair cut
hall=[A((967,903)),A((1004,873)),A((1031,838)),A(ix(L,N,(1105,775))),A(ix(N,C,(1199,775))),A((1273,832))]
start=(921,919)
top=f"M{P(start)} "+" ".join(hall)
wave_ne="Q1250,843 1235,832"
# from the stair cut round the hall to the south-west corridor's south mouth
b=[A((1172,916)),A((1145,955)),A(ix(NE,E,(1145,973))),A(ix(E,SE,(1145,1075))),A(ix(SE,S,(1070,1145))),A(ix(S,SW,(978,1145))),A(m(start))]
bottom=" ".join(b)
nr=[(913,908),(913,882),(904,863),(888,843)]   # corridor east side, hall to chamber
nl=[(872,873),(880,883),(880,908),(889,930),(905,945)]
ln=lambda ps:"L"+" ".join(map(P,ps))
sc=ln([m(p) for p in nr])+" "+A(m(nl[0]),1)+" "+ln([m(p) for p in nl[1:]])
west=A(ix(SW,W,(903,1075)))+" "+A(ix(W,nA,(903,973)))+" "+A(nl[-1])
nc=ln(nl[::-1][1:])+" "+A(nr[-1],1)+" "+ln(nr[::-1][1:]+[start])
floor=f"{top} {wave_ne} A19,19 0 1 0 1216,851 L1216,890 {bottom} {sc} {west} {nc} Z"
wall=f"M1216,890 {bottom} {sc} {west} {nc} "+" ".join(hall)+" "+wave_ne
f='class="rm-f-floor_built"'; w='class="rm-s-wall_built" data-layer="walls"'
ring=lambda y:f"M1235,{y} A19,19 0 1 1 1197,{y} A19,19 0 1 1 1235,{y} Z"
body=f'''<g id="twelfth-floor" data-name="Twelfth Floor">
<path id="floor-1" {f} data-layer="floor-L0" d="{floor}"/>
<path id="wall-t66cef" {w} d="{wall}"/>
</g>
<g id="north-east-stair" data-name="North-East Stair">
<path id="floor-2" {f} data-layer="context" data-covered="no" d="M1216,851 A19,19 0 0 0 1235,832 Q1250,843 1273,832 {A((1216,890))} Z"/>
<path id="wall-1" {w} d="M1158,832 A58,58 0 0 0 1216,890"/>
<path id="wall-2" {w} data-hole="1" d="{ring(832)}"/>
</g>
<g id="south-east-stair" data-name="South-East Stair">
<path id="floor-3" {f} data-layer="floor-L0" d="M1216,1159 A57,57 0 1 0 1273,1216 Q1250,1205 1235,1216 A19,19 0 1 1 1216,1197 Z"/>
<path id="floor-4" {f} data-layer="context" data-covered="no" d="M1216,1159 A57,57 0 0 1 1273,1216 Q1250,1205 1235,1216 A19,19 0 0 0 1216,1197 Z"/>
<path id="wall-tb3e46" {w} d="M1216,1159 A57,57 0 1 0 1273,1216 Q1250,1205 1235,1216"/>
<path id="wall-3" {w} data-hole="1" d="{ring(1216)}"/>
</g>
'''
s=open('out/drawing.svg').read()
i=s.index('</defs>')+7
open('out/drawing.svg','w').write(s[:i]+'\n'+body+'</svg>\n')
