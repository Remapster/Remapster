import re
r="A55,55 0 0 %d %s"
P=lambda s:s
def pit(f): return "M"+" L".join("%d,%d"%f(x,y) for x,y in [(859,1045),(855,1051),(859,1061),(869,1065),(875,1061),(918,1031),(917,1017),(903,1003),(889,1002)])+" Z"
A="A55,55 0 "
north1="M789,1115 L777,1104 L777,1080 L780,1069 L760,1058 L753,1042 L753,878 L760,861 L780,850 "+A+"1 1 872,870 L882,881"
north2="M882,881 L998,881 L1010,868 L1010,821 "+A+"1 1 1038,821 L1038,868 L1050,881 L1131,881"
east1="M1131,881 "+A+"0 1 1161,845 "+A+"0 1 1216,777"
rim=A+"0 1 1271,832 L1271,845"
east2="M1271,845 "+A+"0 1 1272,945 L1272,975 "+A+"0 1 1272,1073 L1272,1104 L1259,1115"
inw="M883,1107 "+A+"0 0 885,1072 L875,1061 M859,1045 L848,1034 "+A+"0 0 800,1043 L792,1051 L783,1040 L783,880 L791,870 L800,877 "+A+"0 0 853,883 L861,903 L878,911"
ine="M878,911 L1131,911 "+A+"0 0 1160,945 L1160,975 "+A+"0 0 1160,1073 L1160,1100 L1165,1107"
ins2="M1165,1107 L1144,1118 L1137,1137 L1137,1234 L1134,1256 L1126,1264 L1108,1266 L1068,1273 L1048,1277 L1041,1265 L1041,1216"
ins1="M1007,1216 L1007,1265 L1000,1277 L980,1273 L940,1266 L922,1264 L914,1256 L911,1234 L911,1137 L904,1118 L883,1107"
outs="M805,1131 L816,1142 "+A+"0 0 858,1136 L869,1125 L881,1137 L881,1236 L877,1262 L897,1291 L918,1298 L940,1295 L976,1295 L1010,1305 L1038,1305 L1072,1295 L1108,1295 L1130,1298 L1151,1291 L1171,1262 L1167,1236 L1167,1137 L1179,1125 L1190,1136 "+A+"0 0 1232,1142 L1243,1131"
scurve="C1222,784 1225,792 1224,800 C1222,816 1198,808 1198,832"
core="A19,19 0 0 0 1236,832"
hole="M1031,768 A7,7 0 1 1 1017,768 A7,7 0 1 1 1031,768 Z"
t=lambda d:re.sub(r"^M\S+ ","",d)
p1=lambda x,y:(x,y); sw=lambda x,y:(1664-x,2176-y); se=lambda x,y:(384+x,2176-y)
# outer ring clockwise; pit mouths follow the pits' near ends
outer=(north1+" "+t(north2)+" "+t(east1)+" "+rim+" "+t(east2)
 +" L1253,1111 L1243,1115 L1239,1125 L1243,1131 ")
def rev_outs():
  return "L1232,1142 "+A+"0 1 1190,1136 L1179,1125 L1167,1137 L1167,1236 L1171,1262 L1151,1291 L1130,1298 L1108,1295 L1072,1295 L1038,1305 L1010,1305 L976,1295 L940,1295 L918,1298 L897,1291 L877,1262 L881,1236 L881,1137 L869,1125 L858,1136 "+A+"0 1 816,1142 L805,1131 L809,1125 L805,1115 L795,1111 Z"
inner=("M1007,1216 "+t(ins1)+" "+A+"0 0 885,1072 L875,1061 L869,1065 L859,1061 L855,1051 L859,1045 L848,1034 "
 +inw.split("L848,1034 ")[1]+" "+t(ine)+" "+t(ins2)+" Z")
floor=outer+rev_outs()+" "+inner+" "+hole
W=lambda d,x="":'<path id="auto" class="rm-s-wall_built" data-layer="walls"%s d="%s"/>'%(x,d)
ctx=lambda d,x='':'<path id="auto" class="rm-f-floor_built" data-layer="context"%s d="%s"/>'%(x,d)
G=[("tower-floor","Fifth Floor",['<path id="auto" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'%floor]),
("west-chambers","West Chambers",[W(north1),W(inw),W(pit(p1)),W(pit(sw))]),
("north-chamber","North Chamber",[W(north2),W(hole,' data-hole="1"')]),
("east-chambers","East Chambers",[W(east1),W(east2),W(ine),W(pit(se))]),
("spiral-stairs","Spiral Stairs",[W("M1216,777 "+rim),W("M1216,777 "+scurve+" "+core+" L1235,823"),
  '<path id="ledge-auto" class="rm-s-wall_built" data-layer="walls" d="M1214,890 A58,58 0 0 0 1271,845"/>']),
("south-stairs","South Stairs",[W(ins1),W(ins2),W(outs),ctx("M1007,1216 L1007,1184 L1041,1184 L1041,1216 Z")])]
import subprocess
s=open("drawing.svg").read()
s=s.replace("</svg>","".join('<g id="%s" data-name="%s"></g>\n'%(a,n) for a,n,_ in G)+"</svg>")
open("out/drawing.svg","w").write(s)
for a,_,e in G:
  r=subprocess.run(["./mgpy","svgq.py","add",a,"".join(e)],capture_output=True,text=True);print(r.stdout,r.stderr)
