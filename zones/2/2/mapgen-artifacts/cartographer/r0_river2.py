import json
p='out/drawing.svg'; s=open(p).read()
a='L1189,1174 L1194,1184"/>'
assert s.count(a)==1
s=s.replace(a,'L1189,1174 L1194,1184 L1194,1194 L1199,1205 L1210,1213 L1228,1214 L1241,1209 L1250,1210 L1256,1218 L1258,1228 L1264,1240"/>')
a='L1146,1010 L1168,1011 L1170,1032'; assert s.count(a)==1
s=s.replace(a,'L1146,1010 L1163,1010 L1169,1015 L1170,1032')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='east-bank']
T={'river-ends':([1096,748,1336,1244],"The river runs on past both ends of the map, and its shores end open. North: at y 752 in the west and y 762 in the east, where the game map ends them. The narrowing that the data has north of there is left out. South: both shores run on to y 1240, the west one at x 1264, the east one at x 1329. Water should fade at both ends, with no line across, and in the south reach y 1240."),
'south-passage':([1136,1182,1268,1244],"The low west bank runs on to North Bank on map 2/1. Nobody can reach either, so its shore and back are light on both maps (F-03, Z-01). Past y 1184 there is no measured data here: the shore turns east and then south as on the game map, and a 3D view of the whole zone shows the same turn. The back of the bank there is by eye from that view.")}
for e in h:
    if e['id'] in T: e['applies_to']['box'],e['text']=T[e['id']]
h.insert(0,{"id":"river-course-drawn","for":["decorator","reviewer"],"applies_to":{"box":[1060,748,1336,1244]},"text":"Remark river-course: where nobody can walk, both shores follow the game map, not the data, so they lie up to about 10 px off the texture. The shores of the North Landing, its headland and its dock stay on the data. The river water needs the new shores as its edge."})
h.insert(1,{"id":"east-bank-left-out","for":["decorator","reviewer"],"applies_to":{"box":[1134,894,1302,1158]},"text":"Remark river-course: the east bank, real ground in the data that nobody can reach, is left out on purpose. Only the river's shore is drawn there, dark, with bare paper behind it. This replaces the light bank of the last run, and what F001 asked for on that side."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 2/2, Carpenters' Landing, r0

## Remark river-course
- **Course:** both shores were drawn again along the game map wherever nobody can walk: `wall-5`, `wall-t6fb37`, `wall-tbeb37` and `wall-tb2429`. The game map has bends of its own at the same places, so some turns remain, but softer.
- **Landings:** the shores of the North Landing, its headland and its dock are unchanged, on the data.
- **East bank:** the light strip is gone, floor and lines. One dark shore line is left (`wall-tb2429`), which now also takes the place of `wall-t0e072` and `wall-4`.
- **Join to 2/1:** the west shore stopped at y 1216, before its turn to the east. It now follows the game map round that turn to (1264, 1240). The east shore ends at the same height, at (1329, 1240).
- **North end:** the shores end where the game map ends them, at y 752 and y 762.

## Unchanged
- The San d'Oria valley, the rock tunnel, the North Landing and the shelf.
- The west bank stays, with light lines, as F001 left it. The remark names only the east bank.

## Checks
- The three loose ends are the open ends of the river.
- The door _02u belongs to the ferry and needs no opening.
- The check lists 53 drops with no line. They were not looked at one by one this round. Nearly all lie in the valley and the landing, which did not change.

## Unsure
- The drawing of 2/1 is not in this folder, so the join was checked only against this game map and a 3D view of the zone, not against 2/1 as drawn now.
- The game map draws no east shore south of about (1295, 1147). From there to y 1184 the line is a smoothed form of the data, and past y 1184 it is by eye from the 3D view.
- The game map leaves the west bank blank too. If it is to go like the east bank, that needs a word from the editors.
""")
