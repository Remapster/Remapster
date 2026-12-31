import re
p="out/decor.svg"; s=open("decor.svg").read()
G={k:[] for k in("foredeck","main-deck","side-decks","hold","stern-cabin")}
def path(g,i,l,c,d): G[g].append(f'<path id="{i}" class="{c}" data-layer="{l}" d="{d}"/>')
PF="rm-f-paper rm-s-decoration"; PB="rm-f-paper rm-s-building"; D="rm-s-decoration"
def mir(pts): return [(2048-x,y) for x,y in pts]
def poly(pts,z=True): return "M"+" L".join(f"{x},{y}" for x,y in pts)+(" Z" if z else "")
def stair(g,i,segs):
    for k,(a,b) in enumerate(segs): path(g,f"{i}-{k+1}","stairs","rm-s-stair",poly([a,b],False))
# hull, bow to stern posts; the cabin's wall closes the stern
hull=[(1012,646),(966,656),(924,684),(894,722),(884,772),(884,1492),(893,1538),(924,1580),(938,1592),(938,1616),(954,1610)]
path("side-decks","hull-west","landmarks","rm-s-detail",poly(hull,False))
path("side-decks","hull-east","landmarks","rm-s-detail",poly(mir(hull),False))
path("foredeck","bow-head","landmarks","rm-s-detail","M1016,663 L1012,646 L1036,646 L1032,663")
path("foredeck","bowsprit","landmarks",PB,"M1018,763 L1020,422 L1028,422 L1030,763 Z")
# cannons
q=lambda t,n:(round(967+.533*t+.847*n),round(740+.847*t-.533*n))
can=[q(5,-6),q(5,6),q(41,7),q(41,-7)]
car=[q(20,-11),q(20,11),q(36,11),q(36,-11)]
for n,f in(("west",lambda q:q),("east",mir)):
    path("foredeck",f"cannon-carriage-{n}","landmarks",PF,poly(f(car)))
    path("foredeck",f"cannon-{n}","landmarks",PB,poly(f(can)))
def hatch(g,i,x0,y0,x1,y1):
    m=(x0+x1)//2
    path(g,i,"decorations",D,f"M{x0},{y0} H{x1} V{y1} H{x0} Z M{m},{y0} V{y1}")
hatch("foredeck","hatch-1",1002,779,1048,807); hatch("foredeck","hatch-2",1002,814,1048,841)
hatch("main-deck","hatch-3",1002,1009,1048,1036); hatch("main-deck","hatch-4",1002,1044,1048,1072)
G["foredeck"].append('<circle id="mast-fore" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1024" cy="892" r="9"/>')
G["main-deck"].append('<circle id="mast-main" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1024" cy="1157" r="9"/>')
for n,f in(("west",lambda q:q),("east",mir)):
    stair("foredeck","stair-foredeck-"+n,[f([(960,y),(995,y)]) for y in range(898,1001,6)])
    stair("main-deck","stair-low-"+n,[f([(960,y),(993,y)]) for y in(1121,1127,1133)])
stair("hold","stair-hold-1",[((x,1184),(x,1206)) for x in range(990,1031,5)])
stair("hold","stair-hold-2",[((x,1210),(x,1231)) for x in range(994,1035,5)])
stair("hold","stair-hold-3",[((x,1311),(x,1333)) for x in range(994,1035,5)])
stair("hold","stair-hold-4",[((x,1337),(x,1359)) for x in range(990,1031,5)])
stair("stern-cabin","stair-cabin",[((1013,y),(1035,y)) for y in range(1425,1461,5)])
fan=[((1003,1561),(1010,1572)),((994,1566),(1004,1577)),((987,1574),(1000,1583)),((983,1585),(999,1590)),((981,1597),(998,1597))]
stair("stern-cabin","stair-dais-west",fan); stair("stern-cabin","stair-dais-east",[mir(q) for q in fan])
path("stern-cabin","dais","decorations",D,"M998,1628 V1597 A26,26 0 0 1 1050,1597 V1628")
path("stern-cabin","captains-table","decorations",PF,"M1008,1600 V1596 A16,14 0 0 1 1040,1596 V1600 H1033 V1597 A9,7 0 0 0 1015,1597 V1600 Z")
path("hold","hold-grate","decorations",D,"M991,1248 H1038 V1294 H991 Z M1014,1248 V1294 M991,1271 H1038")
path("hold","gallery-girders","decorations",D,"M966,1221 V1322 M984,1221 V1322 M959,1246 H984 M959,1297 H984")
path("hold","crate","decorations",PF,"M1067,1277 H1076 V1286 H1067 Z")
G["hold"].append(f'<circle id="barrel" class="{PF}" data-layer="decorations" cx="1085" cy="1282" r="5"/>')
path("side-decks","planks-1","decorations",PF,"M914,1154 L917,1150 L941,1160 L939,1164 Z")
path("side-decks","planks-2","decorations",PF,"M928,1149 L937,1147 L939,1158 L930,1160 Z")
for g,v in G.items(): s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+"\n".join(v)+"\n",s)
open(p,"w").write(s)
