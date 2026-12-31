import re
src=open("out/drawing.svg").read()
head=src[:src.index("</defs>")+7]
def f(x0,y0,cx,cy,x1,y1):
    "two points of a rounded corner"
    out=[]
    for t in (1/3,2/3):
        a,b,c=(1-t)**2,2*t*(1-t),t*t
        out.append((round(a*x0+b*cx+c*x1),round(a*y0+b*cy+c*y1)))
    return [(x0,y0),*out,(x1,y1)]
P=lambda pts,z=False:"M"+" L".join(f"{x},{y}" for x,y in pts)+(" Z" if z else "")
G={}
def add(a,s): G.setdefault(a,[]).append(s)
def floor(a,i,pts,lay="floor-L0",hole=""): add(a,f'<path id="{i}" class="rm-f-floor_built" data-layer="{lay}"'+(' fill-rule="evenodd"' if hole else '')+f' d="{P(pts,True)}{hole}"/>')
def wall(a,i,pts): add(a,f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{P(pts)}"/>')

# north-west hall
nwN=[(1024,712),(1024,692)]+f(992,692,976,692,976,676)+[(976,596),(960,580),(768,580),(720,628),(720,820),(736,836)]+f(816,836,832,836,832,852)+[(832,884),(852,884)]
nwS=[(876,884),(896,884),(896,842),(907,832),(907,808),(896,798)]+f(896,772,896,756,912,756)+[(936,756),(946,767),(974,767),(984,756),(1024,756),(1024,736)]
floor("north-west-hall","floor-1",nwN+nwS)
wall("north-west-hall","wall-t923c6",nwN); wall("north-west-hall","wall-t6bad7",nwS)
wall("north-west-hall","ledge-tb2671",[(832,784),(832,726),(838,714),(862,692),(924,692)])
wall("north-west-hall","ledge-1",[(784,836),(784,770)])
wall("north-west-hall","ledge-2",[(976,644),(908,644)])
# north-east hall
neN=[(1024,692),(1056,692),(1056,628),(1088,596)]+f(1136,596,1152,596,1152,580)+[(1152,566),(1216,566),(1216,604),(1227,614),(1227,642),(1216,652)]+f(1216,676,1216,692,1232,692)+[(1256,692),(1266,681),(1294,681),(1304,692),(1342,692),(1342,756),(1304,756),(1294,767),(1266,767),(1256,756)]+f(1232,756,1216,756,1216,772)+[(1216,796),(1227,806),(1227,834),(1216,844),(1216,884),(1196,884)]
neS=[(1172,884),(1152,884)]+f(1152,868,1152,852,1136,852)+[(1088,852),(1056,820),(1056,756),(1024,756)]
floor("north-east-hall","floor-2",neN+neS)
wall("north-east-hall","wall-tb5041",neN); wall("north-east-hall","wall-tc151c",neS)
wall("north-east-hall","ledge-te7ddd",[(1056,676),(1072,692),(1152,692)])
wall("north-east-hall","ledge-tc151c",[(1056,772),(1072,756),(1152,756)])
# south-west hall
swW=[(832,884),(832,916),(768,916),(736,948)]+f(736,996,736,1012,720,1012)+[(706,1012),(706,1076),(744,1076),(754,1087),(782,1087),(792,1076)]+f(816,1076,832,1076,832,1092)+[(832,1116),(821,1126),(821,1154),(832,1164),(832,1204)]
swE1=[(896,1204),(896,1164),(907,1154),(907,1126),(896,1116)]+f(896,1092,896,1076,912,1076)+[(936,1076),(946,1087),(974,1087),(984,1076),(1024,1076),(1024,1056)]
swE2=[(1024,1032),(1024,1012)]+f(1008,1012,992,1012,992,996)+[(992,948),(960,916),(896,916),(896,884)]
floor("south-west-hall","floor-3",swW+swE1+swE2)
wall("south-west-hall","wall-tb05b8",swW); wall("south-west-hall","wall-tf11b1",swE1); wall("south-west-hall","wall-te6e82",swE2)
wall("south-west-hall","ledge-tb05b8",[(816,916),(832,932),(832,1012)])
wall("south-west-hall","ledge-te6e82",[(912,916),(896,932),(896,1012)])
# south-east hall
seW1=[(1172,884),(1172,890),(1160,900),(1104,900),(1072,932)]+f(1072,996,1072,1012,1056,1012)+[(1024,1012)]
seW2=[(1024,1076)]+f(1056,1076,1072,1076,1072,1092)+[(1072,1156),(1104,1188),(1160,1188),(1172,1198),(1172,1204)]
seE1=[(1196,1204),(1196,1198),(1204,1192),(1220,1192),(1220,1158),(1229,1149),(1229,1131),(1220,1122),(1220,1108),(1204,1092)]+f(1184,1092,1168,1092,1168,1076)+[(1168,1070),(1175,1064),(1184,1056)]
seE2=[(1184,1032),(1175,1024),(1168,1018)]+f(1168,1012,1168,996,1184,996)+[(1204,996),(1220,980),(1220,966),(1229,957),(1229,939),(1220,930),(1220,896),(1204,896),(1196,890),(1196,884)]
floor("south-east-hall","floor-4",seW1+seW2+seE1+seE2)
wall("south-east-hall","wall-t98472",seW1); wall("south-east-hall","wall-ta06c8",seW2)
wall("south-east-hall","wall-t82cfe",seE1); wall("south-east-hall","wall-t10bcc",seE2)
# east room
er=[(1184,1032),(1192,1024),(1204,1024),(1204,996),(1320,996),(1320,1014),(1335,1014),(1335,1074),(1320,1074),(1320,1092),(1204,1092),(1204,1064),(1192,1064),(1184,1056)]
floor("east-chamber","floor-5",er); wall("east-chamber","wall-ta5574",er)
# the two shafts: one drawing, 320 px apart (T-07); supports close the rim (F001)
U=' data-unreached="1"'
def w2(a,i,pts,z=False,u=False): add(a,f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{U if u else ""} d="{P(pts,z)}"/>')
for a,d,n,tw in (("west-shaft",0,6,"wall-t5264b"),("east-shaft",320,8,"wall-1")):
    s=lambda pts:[(x+d,y) for x,y in pts]
    m=lambda pts:[(1728-x+d,y) for x,y in pts]
    k=d//320; c=864+d; fn=10+4*k; wn=8+10*k; pw=2+3*k
    pit=(P(s([(847,1338),(827,1349),(804,1388),(841,1451),(887,1451),(924,1388),(901,1349),(881,1338),(881,1368)]))
         +f" A32,32 0 1 1 {c-17},1368 Z")
    way=f"M{c-17},1320 L{c+17},1320 L{c+17},1368 A32,32 0 1 1 {c-17},1368 Z"
    L=[(852,1204),(827,1204),(827,1322),(813,1322),(796,1351)]
    inn=[(818,1364),(827,1349),(847,1338)]
    floor(a,f"floor-{n}",s(L+inn)+m((L+inn)[::-1]))
    side=[(790,1360),(774,1388),(797,1428),(820,1415),(804,1388),(813,1373)]
    low=[(803,1438),(826,1478),(858,1478),(858,1451),(841,1451),(826,1425)]
    for q,pts in enumerate((s(side),m(side),s(low),m(low))): floor(a,f"floor-{fn+q}",pts)
    add(a,f'<path id="floor-{n+1}" class="rm-f-floor_built" data-layer="floor-L1" d="{way}"/>')
    w2(a,tw,s(L)); w2(a,f"wall-{wn}",m(L))
    for q,(g,pts) in enumerate(((s,side[:3]),(m,side[:3]),(s,low[:3]),(m,low[:3]))): w2(a,f"wall-{wn+1+q}",g(pts),u=True)
    up=[(796,1351),(790,1360),(813,1373),(818,1364)]
    lo=[(797,1428),(803,1438),(826,1425),(820,1415)]
    w2(a,f"wall-{wn+5}",s(up),True); w2(a,f"wall-{wn+6}",m(up),True)
    w2(a,f"wall-{wn+7}",s(lo),True,True); w2(a,f"wall-{wn+8}",m(lo),True,True)
    w2(a,f"wall-{wn+9}",s([(858,1478),(870,1478),(870,1451),(858,1451)]),True,True)
    add(a,f'<path id="wall-{pw}" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{pit}"/>')
    w2(a,f"wall-{pw+1}",s([(847,1280),(847,1338)])); w2(a,f"wall-{pw+2}",s([(881,1280),(881,1338)]))
body="".join(f'\n<g id="{a}" data-name="{a.replace("-"," ").title()}">\n'+"\n".join(v)+"\n</g>" for a,v in G.items())
open("out/drawing.svg","w").write(head+body+"\n</svg>\n")
