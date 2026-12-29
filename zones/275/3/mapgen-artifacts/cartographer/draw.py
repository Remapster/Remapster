import re
f='out/drawing.svg'; s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>'
dd=lambda p:[q for i,q in enumerate(p) if i==0 or q!=p[i-1]]
P=lambda p:' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(dd(p)))
G=[]
n=[0]
def num(k):
    n[0]+=1; return f'{k}-{n[0]}'
def path(p,cls,layer,id,close=False):
    return f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{P(p)}{" Z" if close else ""}"/>'
def group(id,name,floors=(),walls=(),ctx=()):
    o=[]
    for i,p in enumerate(floors): o.append(path(p,'rm-f-floor_built','floor-L0',num('floor'),True))
    for i,p in enumerate(ctx): o.append(path(p,'rm-f-floor_built','context',num('floor'),True).replace(' d=',' data-covered="no"'+' d='))
    for i,p in walls: o.append(path(p,'rm-s-wall_built','walls',i))
    G.append(f'<g id="{id}" data-name="{name}">\n'+'\n'.join(o)+'\n</g>')
def octa(id,name,cx,cy,chains):
    a,b,w=27,9,9
    door={'N':[(cx-w,cy-a),(cx+w,cy-a)],'E':[(cx+a,cy-w),(cx+a,cy+w)],'S':[(cx+w,cy+a),(cx-w,cy+a)],'W':[(cx-a,cy+w),(cx-a,cy-w)]}
    cor={'N':[(cx+b,cy-a),(cx+a,cy-b)],'E':[(cx+a,cy+b),(cx+b,cy+a)],'S':[(cx-b,cy+a),(cx-a,cy+b)],'W':[(cx-a,cy-b),(cx-b,cy-a)]}
    ws=[]
    for tid,d0,d1 in chains:
        p=[door[d0][1]]; k='NESW'.index(d0)
        while True:
            p+=cor['NESW'[k]]; k=(k+1)%4
            if 'NESW'[k]==d1: break
        ws.append((tid,p+[door[d1][0]]))
    group(id,name,[cor['N']+cor['E']+cor['S']+cor['W']],ws)
def corr(id,name,ta,a,tb,b,ctx=()):
    group(id,name,[a+b[::-1]],[(ta,a),(tb,b)],ctx)
w='wall-t'
# halls
n1=[(1033,730),(1033,717),(1074,717),(1096,730),(1136,730),(1158,717),(1174,717)]
n2=[(1186,717),(1199,717),(1199,756),(1186,780),(1186,820),(1199,844),(1199,883),(1186,883)]
n3=[(1174,883),(1158,883),(1136,870),(1085,870),(1070,855)]
n4=[(1061,846),(1046,831),(1046,780),(1033,757),(1033,742)]
group('north-east-hall','North-east hall',[n1+n2+n3+n4],[(w+'9e63e',n1),(w+'34700',n2),(w+'d7ba0',n3),(w+'2b4b7',n4),('ledge-t92829',[(1046,790),(1126,790),(1126,870)])])
h1=[(777,1242),(777,1229),(814,1229),(827,1242),(888,1242),(899,1229),(918,1229)]
h2=[(930,1229),(950,1229),(962,1241),(962,1319),(950,1331),(930,1331)]
h3=[(x,2560-y) for x,y in h1[::-1]]
h4=[(777,1306),(777,1254)]
group('west-hall','West hall',[h1+h2+h3+h4],[(w+'78c2f',h1),(w+'3b27e',h2),(w+'20b24',h3),(w+'2885d',h4),
 ('ledge-t6395b',[(804,1229),(832,1257),(866,1257)]),('ledge-tbfd51',[(804,1331),(832,1303),(866,1303)]),
 ('ledge-t275a7',[(830,1242),(845,1257)]),('ledge-t5a09a',[(830,1318),(845,1303)])],
 )
octa('round-room-north-east','Round room, north-east',1244,672,[(w+'829fc','W','W')])
octa('round-room-north-west','Round room, north-west',924,800,[(w+'225b1','N','S'),(w+'e840a','S','W'),(w+'05f49','W','N')])
octa('round-room-east','Round room, east',1180,992,[(w+'6bce2','N','W'),(w+'b8f00','W','N')])
octa('round-room-middle-ne','Round room, middle, north-east',1116,1056,[(w+'9a326','N','S'),(w+'23e13','S','W'),(w+'0e989','W','N')])
octa('round-room-middle-nw','Round room, middle, north-west',988,1056,[(w+'03b6e','E','S'),(w+'92cdf','S','E')])
octa('round-room-middle-sw','Round room, middle, south-west',988,1184,[(w+'b8e6f','N','E'),(w+'2c973','E','W'),(w+'3cf3e','W','N')])
octa('round-room-middle-se','Round room, middle, south-east',1116,1184,[(w+'dda20','N','E'),(w+'62317','E','W'),(w+'38dbe','W','N')])
octa('round-room-west','Round room, west',668,1248,[(w+'d7dd7','N','E'),(w+'62251','E','N')])
def R(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def C(id,name,ta,a,tb,b,ctx=()): corr(id,name,w+ta,a,w+tb,b,ctx)
C('corridor-north-east','Corridor, north-east','dc8dc',[(1217,663),(1171,663),(1171,717)],'7f41f',[(1217,681),(1189,681),(1189,717)])
C('corridor-hall-west','Corridor, west of the north-east hall','d213b',[(915,773),(915,727),(1033,727)],'c732d',[(933,773),(933,745),(1033,745)])
C('corridor-north-west','Corridor, north-west','87324',[(897,791),(851,791),(851,837),(854,837)],'2c46b',[(897,809),(869,809),(869,837),(866,837)],[R(854,837,866,873)])
C('corridor-hall-south-west','Corridor, south-west of the north-east hall','6e95f',[(915,827),(915,873),(1056,873),(1072,857)],'df815',[(933,827),(933,855),(1048,855),(1059,844)])
C('corridor-hall-south','Corridor, south of the north-east hall','d9005',[(1171,965),(1171,883)],'976c2',[(1189,965),(1189,883)])
C('corridor-east','Corridor, east','e53d6',[(1153,983),(1107,983),(1107,1029),(1110,1029)],'bbf7d',[(1153,1001),(1125,1001),(1125,1029),(1122,1029)])
C('corridor-middle-north','Corridor, middle, north','33d18',[(1015,1047),(1089,1047)],'1b4a6',[(1015,1065),(1089,1065)])
C('corridor-middle-east','Corridor, middle, east','1f0a7',[(1107,1083),(1107,1157)],'57c88',[(1125,1083),(1125,1157)])
C('corridor-middle-west','Corridor, middle, west','8c899',[(979,1083),(979,1157)],'f2901',[(997,1083),(997,1157)])
C('corridor-middle-south','Corridor, middle, south','c7a08',[(1015,1175),(1089,1175)],'c685a',[(1015,1193),(1089,1193)])
C('corridor-west-hall-north','Corridor, north of the west hall','141f4',[(961,1175),(915,1175),(915,1229)],'6abef',[(961,1193),(933,1193),(933,1229)])
C('corridor-south-east','Corridor, south-east','70442',[(1143,1175),(1189,1175),(1189,1288),(1186,1288)],'aa613',[(1143,1193),(1171,1193),(1171,1288),(1174,1288)],[R(1174,1288,1186,1324)])
C('corridor-far-west','Corridor, far west','0ef7d',[(659,1221),(659,1144),(662,1144)],'7fb28',[(677,1221),(677,1144),(674,1144)],[R(662,1108,674,1144)])
C('corridor-west','Corridor, west','53d28',[(695,1239),(777,1239)],'a763e',[(695,1257),(777,1257)])
for i,t,r in (('passage-west-hall-south','Passage south of the west hall',R(918,1331,930,1367)),('passage-west-hall-west','Passage west of the west hall',R(741,1306,777,1318))): group(i,t,ctx=[r])
open(f,'w').write(s.replace('</svg>','\n'.join(G)+'\n</svg>'))
ids=re.findall(r'id="((?:wall|ledge)-t\w+)"',open(f).read()); src=open('walls.svg').read()
print([i for i in ids if 'wall-t'+i.split('-t')[1] not in src], len(ids)-len(set(ids)))
