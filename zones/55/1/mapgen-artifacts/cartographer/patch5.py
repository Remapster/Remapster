import json
s=open('scratch/build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("1403,1259 1398,1266 1388,1273 1386,1280","1403,1259 1399,1262 1392,1266 1387,1268 1387,1280")
r("1358,1280 1356,1271 1351,1266","1375,1280 1375,1269 1372,1267 1366,1265 1360,1266 1356,1269 1351,1266")
r("1358,1280 1386,1280 1394,1316 1362,1318","1375,1280 1387,1280 1387,1318 1375,1318")
r("1186,1123 1180,1141 1172,1144","1179,1120 1186,1122"); r("1195,1124 1204,1127 1199,1147 1206,1148","1195,1124 1212,1129")
r("""604")],layer='context',extra=' data-covered="no"')""","""604")],layer='context',extra=' data-covered="yes"')""")
r("""679 1088,679")],layer='context',extra=' data-covered="no"')""","""679 1088,679")],layer='context',extra=' data-covered="yes"')""")
open('scratch/build.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='southeast-passage': e['text']="Left open on purpose, against the game map, and as wide as 55/2 draws it: the gap x 1375 to 1387 between the rock west of it and the rock at the water. This map's own data does not have these rocks; the zone view of mg view does. In that view one more boulder fills the gap itself: most likely the door _1j2 the brief lists here, so a way that can open (R-07); whether it does in a given mission the data here does not say. The way needs its passage to 55/2; draw no boulder in it. The other ways to 55/2 the brief lists here lie under the west rock (1366,1266), (1367,1280) or are water and wreckage, (1398,1280) and (1405,1258)."
    if e['id']=='cave-passages': e['text']+=" Both tunnels run under rock, so their sides are dashed, as on 55/9 and 55/2."
    if e['id']=='ship': e['text']="The ship is a way between two beaches, so its deck is floor, with the hull as its edge. One line across marks the raised stern deck, about 3 yalms above the main deck, open at the stairs near (1190,1125): the same drawing as on the zone's other maps. Known simplification: low side decks run on past the line on both sides, as dead ends. Stairs also at the bow deck near (1200,1097) and (1210,1099)."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F005","reply":"fixed","text":"The way narrows to the gap x 1375 to 1387, and floor-22 goes on at that width. West of it the wall follows the north foot of the west rock from the cliff, east of it the foot of the rock at the water. In the zone view the gap is filled by one more boulder, most likely the door _1j2 (see F003), so it stays open. The west rock has no top in the collision data either, so that it is fixed rests on 55/2's drawing and on the brief's place for the door, (1381,1269).","changed":["floor-22","wall-t1b839","wall-tdb7f9"]},
{"id":"F006","reply":"fixed","text":"The lines along the sides are gone. One line runs across at the front of the stern deck, open at the stairs near (1190,1125). I ran it to the hull on both sides (ledge-tf1f29 west, wall-38 east), so that the stern deck does not look open there again (F001). I cannot see the other maps' drawings from here; please compare its place.","changed":["ledge-tf1f29","wall-38"]},
{"id":"F007","reply":"fixed","text":"Both strips have data-covered=\"yes\"; their sides are dashed in the preview.","changed":["floor-20","floor-21"]}
],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("cartographer, r1","cartographer, r2").replace("## Round r1","""## Round r2
- F005: the passage to 55/2 is now the gap between two rocks, x 1375 to 1387, as on 55/2.
- F006: the stern deck of the ship has one line across, open at the stairs. The low side decks are no longer shown.
- F007: the two cave passages have dashed sides.

## Round r1""").replace("- F001: the stern deck's lines now end on the hull; the side decks are dead ends.","- F001: the stern deck's lines end on the hull (changed again in r2, F006).")
open('out/report.md','w').write(t)
