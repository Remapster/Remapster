# Builds out/drawing.svg for 184/3. All round walls are arcs of radius 57 (the halls' own circles).
import re
A="A57,57 0 0 1 "; B="A57,57 0 1 1 "
H1=f"790,987 L775,977 L775,948 {A}776,844 {B}889,836 {A}917,876 {A}960,908 {A}1005,874 {A}1031,836 L1031,815 L1046,805"
H2a=f"1061,790 L1071,775 L1101,775 {A}1204,776 {A}1271,849 L1295,873 L1295,969"
E1=f"{A}1295,1079"; 
H2b=f"L1255,874 {A}1209,889 {A}1172,918 {A}1145,955 L1145,973 {A}1145,1075 L1145,1105 L1130,1115"
H3a=f"1115,1130 L1105,1145 L1075,1145 {A}1039,1175"
H3b=f"1009,1175 {A}973,1145 L943,1145 L933,1130"
H4=f"918,1115 L903,1105 L903,1082 {A}876,1043 {A}838,1017 L815,1017 L805,1002"
mW=[(805,1002),(809,996),(805,988),(797,984),(790,987)]
W=mW+[(748,1017),(739,1034),(758,1053),(775,1044)]
mp={"west":lambda p:p,"north":lambda p:(p[0]+256,1792-p[1]),"south-west":lambda p:(p[0]+128,p[1]+128),"south-east":lambda p:(1920-p[0],p[1]+128)}
P=lambda pts:" L".join(f"{x},{y}" for x,y in pts)
ch={k:[f(p) for p in W] for k,f in mp.items()}
mo=lambda k,rev=False: " L"+P((ch[k][:5][::-1] if rev else ch[k][:5])[1:-1])+" L"
ring="A19,19 0 1 0 "
# floor, clockwise, with the mouths of the channels cut out
floor=("M"+H1+mo("north",True)+H2a+" "+E1+f" L1295,1175 L1271,1199 {A}1216,1273 L1216,1235 "
 +ring+"1197,1216 A24,24 0 0 1 1160,1212 "+f"{A}1255,1174 L1265,1164 L1265,1079 {A}1265,969 L1265,884 "+H2b
 +mo("south-east",True)+H3a+f" L1039,1225 {B}1009,1225 L"+H3b+mo("south-west")+H4+mo("west")[:-2]+" Z")
sq="M966,966 L1082,966 L1082,1082 L966,1082 Z"
hole="M1018,1280 A6,6 0 1 1 1030,1280 A6,6 0 1 1 1018,1280 Z"
ctx=f"M1216,1273 {A}1160,1212 A24,24 0 0 0 1197,1216 A19,19 0 1 1 1216,1235 Z"
w=lambda i,d,x="":f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{x} d="{d}"/>'
f=lambda i,d,l="floor-L0",x="":f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"{x} d="{d}"/>'
rot=lambda x,y:f"{1664-x},{2048-y}"
idn=lambda x,y:f"{x},{y}"
def warp(n,t):
 return [f(dict(north="floor-3",south="floor-4")[n],f"M{t(839,815)} A15,15 0 1 1 {t(849,825)} Z","floor-L1"),
         w(dict(north="ledge-1",south="ledge-2")[n],f"M{t(828,826)} L{t(839,815)} A15,15 0 1 1 {t(849,825)} L{t(838,836)}")]
def circ(cx,cy,r): return f"M{cx-r},{cy} A{r},{r} 0 1 1 {cx+r},{cy} A{r},{r} 0 1 1 {cx-r},{cy} Z"
G=[("main-hall","Main hall",[f("floor-1",floor+" "+sq+" "+hole,x=' fill-rule="evenodd"'),
  w("wall-1","M"+H1),w("wall-2","M"+H2a),w("wall-3","M1265,969 L1265,884 "+H2b),w("wall-4","M"+H3a+" L1039,1225"),w("wall-5","M1009,1225 L"+H3b),w("wall-6","M"+H4),w("wall-tb970d",sq)]+warp("north",idn)),
 ("east-chamber","East chamber",[w("wall-7",f"M1295,969 {E1} L1295,1175 L1271,1199"),w("wall-8",f"M1255,1174 L1265,1164 L1265,1079 {A}1265,969")]),
 ("stair-chamber","Stair chamber",[f("floor-5",ctx),w("wall-9",f"M1271,1199 {A}1216,1273 {A}1160,1212 {A}1255,1174"),w("ledge-ta06dd","M1160,1212 A24,24 0 0 0 1197,1216 A19,19 0 1 1 1209,1234")]),
 ("south-chamber","South chamber",[w("wall-tcfeb6",f"M1039,1225 {B}1009,1225"),w("wall-tc6d96",hole,' data-hole="1"')]),
 ("warp-chamber","South-west chamber",[f("floor-2",circ(832,1216,57)),w("wall-tfbcb8",circ(832,1216,57))]+warp("south",rot)),
 ("channels","Channels",[w(f"wall-{10+i}","M"+P(v)+" Z") for i,v in enumerate(ch.values())])]
import math
def curves(d):
 """every arc as cubics of at most 60 degrees, on whole px"""
 out=[];cur=None
 for c,a in re.findall(r"([MLAZ])([^MLAZ]*)",d):
  n=[int(v) for v in re.findall(r"-?\d+",a)]
  if c!="A":
   if c=="Z": out.append("Z")
   else: cur=(n[0],n[1]); out.append(f"{c}{n[0]},{n[1]}")
   continue
  r,_,_,lg,sw,x,y=n; x0,y0=cur
  if r<50: out.append("A"+a.strip()); cur=(x,y); continue
  dx,dy=x-x0,y-y0; q=math.hypot(dx,dy); r=max(r,q/2); h=math.sqrt(max(0,r*r-q*q/4)); s_=1 if lg!=sw else -1
  cx=(x0+x)/2-s_*h*dy/q; cy=(y0+y)/2+s_*h*dx/q
  a0=math.atan2(y0-cy,x0-cx); a1=math.atan2(y-cy,x-cx); t=(a1-a0)%(2*math.pi)
  if not sw: t-=2*math.pi
  k=max(1,math.ceil(abs(t)/(math.pi/3)-.05)); st=t/k; m=4/3*math.tan(st/4)*r
  px,py=x0,y0
  for i in range(k):
   u,v=a0+i*st,a0+(i+1)*st
   ex,ey=(x,y) if i==k-1 else (round(cx+r*math.cos(v)),round(cy+r*math.sin(v)))
   c1=(round(px-m*math.sin(u)),round(py+m*math.cos(u))); c2=(round(ex+m*math.sin(v)),round(ey-m*math.cos(v)))
   out.append(f"C{c1[0]},{c1[1]} {c2[0]},{c2[1]} {ex},{ey}"); px,py=ex,ey
  cur=(x,y)
 return " ".join(out)
s=open("out/drawing.svg").read()
s=s[:s.index("</defs>")+7]+"\n"+"\n".join(f'<g id="{a}" data-name="{b}">\n'+"\n".join(c)+"\n</g>" for a,b,c in G)+"\n</svg>\n"
s=re.sub(r' d="([^"]*)"',lambda m:' d="'+(m[1] if "A6,6" in m[1] and "A57" not in m[1] else curves(m[1]))+'"',s)
open("out/drawing.svg","w").write(s)
