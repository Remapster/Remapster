import re
D="M754,1006 V870 L762,861 L782,852 A54,54 0 1 1 794,870 L782,882 V1000 L792,1010 H870 L882,998 V914 L914,882 H998 L1010,870 V820 A54,54 0 1 1 1038,820 V870 L1050,882 H1134 L1166,914 V998 L1178,1010 H1228 A54,54 0 0 1 1266,972 V882 L1255,872 A56,56 0 1 1 1268,853 L1286,861 L1294,870 V972 A54,54 0 0 1 1294,1076 V1262 L1262,1294 H1076 A54,54 0 0 1 972,1294 H870 L861,1286 L852,1266 A54,54 0 1 1 870,1178 L882,1166 V1050 L870,1038 H786 Z"
A="M920,910 H1128 L1138,920 V1126 L1126,1138 H1042 L1010,1170 V1228 A54,54 0 0 0 972,1266 H882 L870,1254 A54,54 0 0 0 882,1196 L902,1187 L910,1178 V920 Z"
B="M1178,1038 H1228 A54,54 0 0 0 1266,1076 V1126 L1254,1138 H1178 L1166,1126 V1050 Z"
C="M1048,1166 H1254 L1266,1178 V1256 L1256,1266 H1076 A54,54 0 0 0 1038,1228 V1176 Z"
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'
F='<path id="%s" class="rm-f-floor_built" data-layer="%s" fill-rule="evenodd" d="%s"/>\n'
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n{b}</g>\n'
b=g("fourth-floor","Fourth floor",F%("floor-1","floor-L0"," ".join((D,A,B,C)))+W%("wall-t6a85c",D)+W%("wall-ta769e",A)+W%("wall-tbbf23",B)+W%("wall-t12973",C))
def plat(i,n,w,cx,cy,sx,sy):
    p=lambda x,y:f"{cx+sx*x},{cy+sy*y}"   # steps towards (sx,sy)
    s=1 if sx*sy<0 else 0
    s=1-s
    arc=f"M{p(24,15)} L{p(14,5)} A15,15 0 1 {1-s} {p(5,14)} L{p(15,24)}"
    disc=f"M{p(14,5)} A15,15 0 1 {1-s} {p(5,14)} Z"
    return g(i,n,F%({"platform-nw":"floor-2","platform-e":"floor-3","platform-sw":"floor-4"}[i],"floor-L1",disc)+W%(w,arc))
b+=plat("platform-nw","Northwest warp platform","ledge-t73cae",853,811,-1,1).replace("ledge-t73cae","ledge-tea3df")
b+=plat("platform-e","East warp platform","ledge-t73cad",1301,1045,-1,-1)
b+=plat("platform-sw","Southwest warp platform","ledge-t08e94",811,1237,1,-1)
import sys
st=W%("wall-tf536d","M1216,851 A19,19 0 1 1 1235,832")
if 'ctx' in sys.argv: st=F%("floor-5","context","M1235,832 H1272 A56,56 0 0 1 1262,864 L1232,843 A19,19 0 0 0 1235,832 Z")+st
if 'edge' in sys.argv: st+=W%("ledge-1","M1235,832 H1272")
b+=g("stair-hall","Northeast stair hall",st)
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(re.sub(r'(</style></defs>\n).*',lambda m:m[1]+b+'</svg>\n',s,flags=re.S))
