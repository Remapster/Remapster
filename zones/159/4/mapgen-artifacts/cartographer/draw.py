import re
P=lambda pts,close=False:"M"+" L".join(f"{x},{y}" for x,y in pts)+(" Z" if close else "")
M=lambda pts:[(2048-x,y) for x,y in pts]
up=[(947,883),(947,809),(958,795),(947,784),(947,745),(988,704)]
hall=up+M(up)[::-1]
lo=[(973,897),(973,819),(978,814),(990,826)]
halls=lo+M(lo)[::-1]
outer=[(947,883),(832,883),(823,887),(819,896),(819,1005),(864,1005),(864,1043),(819,1043),(819,1101),(781,1101),(781,1203),(819,1203),(819,1280),(823,1289),(832,1293),(915,1293)]
inN=[(973,897),(969,905),(960,909),(845,909),(845,979),(890,979),(890,1069),(845,1069),(845,1101),(883,1101),(883,1139),(896,1139)]
inS=[(896,1165),(883,1165),(883,1203),(845,1203),(845,1267)]
cs=[928,992,1056,1120]
rooms={c:[(c-6,1301),(c-16,1301),(c-16,1328),(c+16,1328),(c+16,1301),(c+6,1301)] for c in cs}
sq=[(807,1146),(807,1127),(857,1127),(857,1178),(807,1178),(807,1158)]
inner=[(807,1158),(816,1158),(816,1168),(848,1168),(848,1136),(816,1136),(816,1146),(807,1146)]
# floor
south=[]
for c in cs: south+=[(c-13,1293),(c-13,1301)]+rooms[c][1:5]+[(c+13,1301),(c+13,1293)]
fo=outer[:-1]+south+M(outer[:-1])[::-1]+hall[::-1][1:-1]
core=inN+inS+M(inS)[::-1]+M(inN)[::-1]+halls[::-1][1:-1]
ring=sq+inner[1:-1]
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
def sgn(p,s): return p if area(p)*s>0 else p[::-1]
floor=" ".join([P(sgn(fo,1),1),P(sgn(core,-1),1),P(sgn(ring,-1),1),P(sgn(M(ring),-1),1)])
W=lambda i,d:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
R=lambda i,d:f'<path id="{i}" class="rm-s-room" data-layer="interiors" d="{d}"/>'
F=lambda i,l,d:f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" d="{d}"/>'
between=" ".join(P([(a+13,1301),(a+13,1293),(b-13,1293),(b-13,1301)]) for a,b in zip(cs,cs[1:]))
pas=[(896,1139),(932,1139),(932,1165),(896,1165)]
G=[("temple-floor","Temple floor",[F("floor-1","floor-L0",floor)]),
("north-hall","North hall",[W("wall-t1096e",P([(909,883)]+hall+[(1139,883)])),W("wall-ta2912",P([(973,860)]+halls[1:-1]+[(1075,860)]))]),
("west-corridors","West corridors",[F("floor-2","context",P(pas,1)),W("wall-t46594",P([(909,883)]+outer[1:]+[(915,1301)])),W("wall-t8eb99",P([(973,860)]+inN)),W("wall-tb165b",P(inS+[(883,1267)])),W("wall-t87f00",P([(812,1146)]+sq+[(812,1158)])),R("floor-4",P([(812,1158)]+inner[1:-1]+[(812,1146)]))]),
("east-corridors","East corridors",[F("floor-3","context",P(M(pas),1)),W("wall-t365f0",P(M([(909,883)]+outer[1:]+[(915,1301)]))),W("wall-tfd3a5",P(M([(973,860)]+inN))),W("wall-t325cb",P(M(inS+[(883,1267)]))),W("wall-t706fc",P(M([(812,1146)]+sq+[(812,1158)]))),R("floor-5",P(M([(812,1158)]+inner[1:-1]+[(812,1146)])))]),
("south-corridor","South corridor",[W("wall-t17e5b",P([(883,1267),(1165,1267)])),W("wall-t371b7",between)]+[R(i,P(rooms[c])) for i,c in zip(["floor-6","floor-7","floor-8","floor-9"],cs)])]
s=open("drawing.svg").read()  # the empty start file
body="\n".join(f'<g id="{i}" data-name="{n}">\n'+"\n".join(e)+"\n</g>" for i,n,e in G)
open("out/drawing.svg","w").write(s.replace("</svg>",body+"\n</svg>"))
