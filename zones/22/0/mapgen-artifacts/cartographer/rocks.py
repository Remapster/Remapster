import re
p='out/drawing.svg'; s=open(p).read()
R={'floor-1':[[(1061,899),(1066,899),(1069,902),(1069,908),(1064,910),(1060,908),(1058,905)]],
'floor-4':[
 [(1644,1229),(1650,1229),(1652,1233),(1651,1238),(1648,1239),(1644,1238),(1642,1234)],
 [(1618,1251),(1624,1252),(1626,1256),(1625,1260),(1627,1263),(1624,1267),(1622,1267),(1619,1264),(1619,1258),(1616,1256)],
 [(1513,1234),(1517,1234),(1520,1238),(1520,1241),(1516,1244),(1512,1243),(1510,1238)],
 [(1459,1315),(1462,1316),(1465,1322),(1464,1327),(1460,1329),(1457,1328),(1455,1323)],
 [(1439,1119),(1451,1120),(1451,1126),(1450,1133),(1438,1132),(1437,1129)],
 [(1449,1328),(1453,1330),(1452,1333),(1448,1337),(1444,1337),(1443,1333)],
 [(1528,1381),(1534,1382),(1536,1385),(1535,1389),(1530,1390),(1526,1384)],
 [(1503,1087),(1507,1088),(1510,1095),(1507,1097),(1501,1093),(1501,1089)],
 [(1503,1125),(1507,1125),(1510,1128),(1510,1133),(1506,1133),(1502,1131),(1501,1127)]]}
def ar(q): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
P=lambda t:[tuple(map(int,x)) for x in re.findall(r'(\d+),(\d+)',t)]
D=lambda q:'M'+' L'.join('%d,%d'%x for x in q)+' Z'
for f,rs in R.items():
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"/>'%f,s)
    sp=[P(x) for x in m[1].split('Z') if x.strip()]
    print(f,[ar(x)>0 for x in sp])
    new=[r[::-1] if (ar(r)>0)==(ar(sp[0])>0) else r for r in rs]
    s=s.replace(m[1],m[1]+' '+' '.join(map(D,new)))
    gid={'floor-1':'western-ground','floor-4':'southeastern-ground'}[f]
    i=s.index('</g>',s.index('<g id="%s"'%gid))
    s=s[:i]+''.join('<path id="rock-c%d-%d" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(r[0][0],r[0][1],D(r)) for r in new)+s[i:]
open(p,'w').write(s)
import json
H=json.load(open('out/handoff.json')); h={e['id']:e for e in H}
h['spire-ground'].update(text="Feedback spire-ground-plain-floor: the way to the Spire and the ground round it are ordinary floor on floor-L0, with full-strength natural walls, no fade and no context, although the data has no walkable floor round the Spire. The floor is whole under the tower; the tower is the decorator's, centre about 800,1216, radius about 62 px. By L-14 or the page for dungeons: no arrow on the way, only the zone's name.".replace("By L-14 or the page for dungeons","By the dungeon page of the style guide"))
h['pits']['text']="The five openings in the grounds drop into empty air, so they are pits, not holes. The small gap beside four of them (about 1008,949; 1099,688; 1355,1136; 1099,1392) is plain floor now, without a line, as W-12 asks (it names this map, K-9)."
h['ruins']['text']="Straight lines inside the western ground are ruined brick walls that block the way. One real doorway is open, at 598,829. By feedback close-shut-ruin-door the opening at 627,838 is closed (a door stands shut there), and by close-ruin-wall-gap the wall at x 553 runs without a gap from y 720 to 783. Their free ends are meant. Shorter wall pieces, posts and the feet of arcades are left out."
r=h['rocks']; r['applies_to']={'box':[1050,890,1663,1395]}
r['text']="The small closed outlines without a mark are rocks people walk round, about 10 px across or more, with bare paper inside, as the dungeon page asks. Ten are new this round, ids rock-c...: 1064,904; 1647,1234; 1621,1259; 1515,1239; 1460,1322; 1444,1126; 1448,1332; 1531,1386; 1506,1092; 1506,1129. A rock stencil from the last run on one of them would double it: finding F001. Smaller rocks and all trees are left out. The snow patches are plain floor and have no line."
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
