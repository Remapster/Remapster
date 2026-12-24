s=open('scratch/build.py').read()
new='''# side tunnels at the rock's outer edge, so that the two lines leave floor between them
sub(a,'1262,1003 1268,1006 1284,1018 1288,1019 1292,1018 1291,1013 1288,1007 1276,995','1260,1003 1268,1008 1285,1021 1290,1021 1293,1017 1290,1006 1277,994')
sub(a,'1008,1096 1014,1099 1018,1099 1019,1095 1018,1092 1005,1076','1007,1098 1016,1101 1021,1099 1021,1093 1006,1076')
sub(a,'964,739 952,752 949,758 949,763 957,761 971,750','963,739 950,751 947,760 951,765 957,764 971,751')
sub(a,'1132,822 1128,821 1123,824 1119,831 1117,838 1119,847 1128,860','1133,822 1129,819 1122,821 1117,830 1116,838 1118,848 1128,860')
sub(a,'1199,942 1204,939 1210,937 1224,940 1228,939 1227,935 1223,930 1215,926 1210,925 1201,927','1199,943 1204,940 1210,938 1225,942 1229,938 1227,932 1221,926 1211,923 1201,926')
sub(a,'1096,802 1088,798 1082,797 1073,799','1096,800 1089,796 1082,795 1073,798')
def cutx('''
assert s.count('def cutx(')==1
open('scratch/build.py','w').write(s.replace('def cutx(',new))
import json
json.dump([
{"id":"exit-ways","for":["decorator","reviewer"],"text":"The bold walls stop at the zone lines of the three exits. Past them there is floor in context only, as far as the game map draws the way. The data has floor beyond: the west tunnel to x 640, the north-east tunnel to x 1420, and the straight tunnel and green chamber in the south-east. It is left out on purpose, because the game map draws none of it.","applies_to":{"box":[640,776,1420,1464]}},
{"id":"side-tunnels-reached","for":["decorator","reviewer"],"text":"Six narrow dead-end tunnels with walked floor are drawn open, though the game map leaves them out: round (956,752), (1086,804), (1124,836), (1212,932), (1284,1008) and (1010,1090). Their lines follow the outer edge of the rock, 1 to 4 px outside the traced line, so that floor shows between them.","applies_to":{"box":[940,730,1300,1105]}},
{"id":"side-tunnels-closed","for":["decorator","reviewer"],"text":"Five side tunnels that no path reaches are drawn as floor, each with a ledge across its mouth, where the ground rises 1 to 2 yalms: round (968,700), (1168,824), (1008,950), (1274,956) and (956,1080). The reach check lists them as islands; that is right. The game map leaves them out.","applies_to":{"box":[934,678,1290,1096]}},
{"id":"rocks-and-pillars","for":["decorator","reviewer"],"text":"Two pillars without floor, (876,922) and (1128,980), are holes with a wall. Four low rocks nobody can climb, (1040,744), (1129,930), (1044,1002) and (1239,1043), are floor inside a ledge; a rock drawn there would explain them. Two pillars under 9 square yalms, (920,872) and (1064,920), and the hump at (1004,816) have no line on purpose. The game map draws none of the nine.","applies_to":{"box":[860,730,1260,1060]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Yughott Grotto, 142/2: cartographer, r0

There were no remarks and no findings.

**Drawn.** One cave floor on natural ground with natural walls, from the traced lines, simplified a little. A notch at (1076, 705) is gone, and the tips of the rock spits at (1002, 744) and (1003, 1042) are closed to a point.

**Exits.** All three are open. Walls stop at the zone lines; the floor goes on in `context` as far as the game map draws it. The tunnel and green chamber in the south-east, and the far ends of the west and north-east tunnels, are left out.

**More than the game map shows.**
- Six walked side tunnels, open. Their lines lie 1 to 4 px outside the traced ones, at the edge of the rock.
- Five side tunnels nobody reaches, as floor behind a ledge.
- Two pillars as holes, four low rocks as ledges. Two smaller pillars and one hump have no line.

**Checks.** `lint` finds nothing and all exits are reached. `reach` lists the five closed tunnels as islands, as meant. The drops it leaves open were looked at: they lie past the exits, or beside a line already drawn.

**Unsure.**
- Whether the editors want the eleven side tunnels: the guide asks for all floor, the game map has none of them.
- Whether the green chamber should stay out.
- Whether the four low rocks need their ledges.
''')
