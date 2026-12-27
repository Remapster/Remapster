s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("# banks under the bridges","""# the edges as drawn: from shore line to shore line
BE={
'b1':("982,830 983,836 984,844","990,832 991,837 992,843"),'b2':("954,857 965,862 970,863","956,866 963,869 968,870"),
'b3':("912,890 911,899","922,884 919,891 919,898"),'b5':("931,1140 930,1150 932,1157","937,1143 937,1151 939,1159"),
'b6':("951,1169 962,1167 967,1168","950,1178 962,1175 969,1177"),'b7':("1059,1086 1057,1092 1057,1099","1069,1084 1066,1091 1065,1097"),
'b4':("1050,1144 1054,1153 1056,1163","1059,1149 1062,1152 1063,1157"),'pn':("1197,1062 1199,1065","1205,1060 1207,1063"),'ps':("1182,1160 1182,1168","1191,1162 1192,1167")}
# banks under the bridges""")
r("for k,(l,r,a) in B.items():\n    wall(","for k,(_,_,a) in B.items():\n    l,r=BE[k]\n    wall(")
r("1167,1156 1172,1155 1176,1160 1182,1168","1166,1157 1171,1158 1175,1163 1182,1168")
r("1188,1072 1190,1078 1180,1083","1186,1072 1186,1078 1179,1083")
r("1187,1123 1179,1151","1188,1123 1182,1146"); r("1195,1124 1205,1127 1197,1154","1195,1124 1203,1127 1197,1147")
s=s.replace("""604")],layer='context')""","""604")],layer='context',extra=' data-covered="no"')""").replace("""679 1088,679")],layer='context')""","""679 1088,679")],layer='context',extra=' data-covered="no"')""")
open('scratch/build.py','w').write(s)
import json
json.dump([
{"id":"north-ledge","for":["decorator","reviewer"],"meant":True,"text":"The data has a small ledge of floor here, cut at y 704 as a way to 55/9. Steep rock parts it from the north beach and nobody gets to it from this map, so only the coast line is drawn, as on the game map: land, no floor, no passage.","applies_to":{"box":[900,680,950,745]}},
{"id":"northeast-ledge","for":["decorator","reviewer"],"text":"Another cut-off bit of the next map's beach (floor in the data at 1064-1088, 782-810), behind steep rock. Drawn as coast line only, as on the game map.","applies_to":{"box":[1040,780,1120,840]}},
{"id":"southeast-passage","for":["decorator","reviewer"],"text":"Known difference from the game map: it closes the beach here, but in the data the beach runs on south past two boulders to 55/2, so it is open. It needs its passage to 55/2. The ways to 55/2 the brief lists at (1398,1280) and (1405,1258) are water and wreckage beside it.","applies_to":{"box":[1350,1245,1412,1325]},"meant":True},
{"id":"cave-passages","for":["decorator","reviewer"],"text":"Known difference from the game map: the north cave is open north (55/9) and east (55/2), as in the data. The game map shows it closed.","applies_to":{"box":[1030,600,1130,700]}},
{"id":"gates","for":["decorator","reviewer"],"text":"Three gates (doors _1jx, _1jz, _1jy): each is the gap between two closed rock outlines. The rocks are solid, not holes: paper inside, and a boulder landmark helps. The gap is the true opening; the door's box is longer and runs into both rocks, so the door check names them.","applies_to":{"box":[838,1021,899,1083]}},
{"id":"gate-east","for":["decorator","reviewer"],"text":"The east gate, as in 'gates'.","applies_to":{"box":[1091,947,1160,1006]}},
{"id":"gate-south","for":["decorator","reviewer"],"text":"The south gate, as in 'gates'.","applies_to":{"box":[979,1261,1018,1341]}},
{"id":"middle-rocks","for":["decorator","reviewer"],"text":"West and east beach do not join here: solid boulders from the cliff to the water. Land without floor, on purpose.","applies_to":{"box":[944,1080,984,1156]}},
{"id":"sea","for":["decorator","reviewer"],"text":"Sea lies on the outer side of every shore line and in the bays between the beaches, also between the islands and in the bay north of the south gate. The spaces enclosed by cliff lines are land. Two rocks stand in the sea near (1118,1100) and (1124,1160), and small ones near (997,1235); the game map shows none of them and they are not drawn.","applies_to":{"box":[768,684,1410,1310]}},
{"id":"plank-bridges","for":["decorator","reviewer"],"text":"Seven plank bridges join the islands and two gangways the ship. Their banks are on walls-hidden; with water drawn along them compose should leave those faint lines out. _1j1 is the box of the bridge at (917,892): nothing blocks it.","applies_to":{"box":[900,820,1072,1180]}},
{"id":"ship","for":["decorator","reviewer"],"text":"The ship is a way between two beaches, so its deck is floor, with the hull as its edge. The lines at the stern are the raised deck, about 3 yalms up. Stairs: at the stern deck near (1191,1123), and at the bow deck near (1200,1097) and (1210,1099).","applies_to":{"box":[1170,1055,1228,1170]}},
{"id":"wreck","for":["decorator","reviewer"],"text":"The broken ship in the water here is not floor and not on the game map: not drawn.","applies_to":{"box":[1052,836,1136,904]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Ilrusi Atoll, 55/1: cartographer, r0

No remarks or findings to answer. First drawing: beaches, islands, tunnels and caves as natural ground, seven plank bridges and the ship as laid floor.

## On purpose
- Lines were redrawn along the traced walls and the walkable floor with few points; driftwood, small nooks and the mound on two islands are left out.
- The north cave is open to 55/9 and 55/2 and the southeast beach to 55/2, as in the data. The game map closes all three.
- Two bits of beach in the north, near (932,712) and (1078,796), cannot be reached from this map: coast line only.
- The three gates are gaps between solid rocks. The middle rocks close the way between west and east beach.
- The wreck in the northeast, the rocks in the sea and the stepped rocks at the west end are not floor.

## Unsure
- The ledge near (932,712) is listed as a way to 55/9. I judged from the 3D views that nobody gets there from the north beach.
- The raised stern deck has a line; the bow deck has none, as its stairs take up nearly the whole edge.
- The rock ramps to the ship have short drops at their sides, up to about 2 yalms, without lines.
- The coast lines past the data's edge in the north and northeast follow the game map and the 3D view only roughly.
""")
