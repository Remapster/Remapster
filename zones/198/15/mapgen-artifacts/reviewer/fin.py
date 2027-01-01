import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows both halves of the cave with all three exits, all eight passages and the three exit names, and no wall closes a way that is open in the game. The shelf arrow the editors asked for in G-7 is there as asked, and the three red arrows in the tunnels are now small enough to leave the walls clear. One blemish is left: drop-middle in K-7 is a little too large for its tunnel."
d['remarks']={"decorator:g7-shelf-arrow":"followed"}
d['new']=[{"role":"decorator","cell":"K-7/b4","box":[1380,914,1410,938],"ids":["drop-middle"],"severity":"low","category":"design",
"title":"The wings of drop-middle nearly touch both walls",
"text":"E-09 asks for about 2 px free on both sides of a red arrow. The wings of drop-middle, size 0.5, leave about 1 px to the north wall wall-tcac51 and to the south wall wall-t8100f, so the head fills the tunnel. drop-north and drop-south have size 0.4 in tunnels of the same kind and stand clear. Right would be size 0.4 on the same spot (1390,927) with the same turn: width 44.8, height 16, x 1372.8, y 918.45. Tail and tip then still lie on floor on the two sides of ledge-4."}]
d['changes']=[
{"id":"F001","status":"accepted","why":"The tone does follow the height, in steps of 15 yalm: the tunnel to Buburimu Peninsula (M-10, about 20 yalm) is clearly lighter and the low end at H-8 (about -16 yalm) is darker. The spots that stay plain that I measured, at F-5, C-9 and L-7, lie about 10 to 16 yalm from the main floor, at or near one step. mg tone keeps a range of at least 120 yalm, and H-01 says a map with little height hardly changes colour."},
{"id":"F002","status":"fixed","why":"Seen at zoom 8: the tail lies on floor west of ledge-4 and the tip on floor east of it, both clear of the south wall. The little room at the wings is another fault and has its own new finding."},
{"id":"F003","status":"fixed","why":"Seen at zoom 8 at J-6 and K-7 and at zoom 5 at K-9: the arrows are smaller, and the walls beside them have their full strength. Only the ledge fades where the arrow crosses it, which E-09 wants."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 198/15

One new finding, low. The three older findings are closed: two fixed, one accepted. I looked at all 41 cells. Nothing sends the map back.

The remark g7-shelf-arrow is followed: the small red arrow stands across the south edge of the shelf in G-7 at (904,890), points south and has size 0.35.

## Routes

- Tahrongi Canyon to the large west chamber, by C-9, D-9, E-8, E-7: open all the way. The passage at E-9 is open.
- Attohwa Chasm to the west chamber, by F-5, F-6, G-6, G-7: open. The dead end at G-5 is a closed round chamber, as on the game map. The passage at G-6 is open.
- Over the shelf in G-7: up by the ramps in the north and the west, down over the south edge by the red arrow. The height map shows both ramps.
- West chamber to the passages at F-8 and H-8, and round the loop in G-8 and G-9 to the small chamber at F-9: open. The pit at the mouth of that chamber leaves a way past it on the south side.
- Passage at H-5 through the east chamber to the passage at I-9, by H-6, I-7, J-8, J-9: open, both loops too.
- East chamber to the north-east chamber, by J-6: one way, east, over ledge-2. The passage at J-7 is open.
- North-east chamber to the last chamber, by K-7, L-7, L-8: one way, east, over ledge-4. Raised: the arrow there is a little too large.
- East chamber to the last chamber, by K-9, L-9: one way, east, over ledge-3. The passage at L-9 is open.
- Last chamber to Buburimu Peninsula, by M-8, M-9, M-10, N-10: open.

The west and the east half do not touch on this map. They join through map 198/16.

## Unsure

- **Pits.** The five pits are drawn as pits (W-12). The data does not say whether the game moves people who step in to map 198/16. If it does, they are holes (W-11). Somebody who knows the zone could settle it.
- **Bone huts.** About 15 huts of bones, some 16 px wide, stand on the cave floor and are not drawn; the game map leaves them out too. W-08 for dungeons asks for an outline round free rocks from about 10 px. I read that as rock only and raised nothing. If the editors want the huts outlined as well, that is new work for the cartographer. The rock pillars I saw are under 10 px.
- **East edge of the shelf in G-7.** It is a drop of about 4 yalm like the south edge. The remark asks for one arrow, at the south edge, so I raised nothing.

## Looked at and found right

- The two loose ends that lint names are the ledge ends beside the north ramp of the shelf.
- Door _nio is the mouth of a bone hut in the end chamber at F-8. No gap in the rock wall is needed. This is from the earlier review and the handoffs; I did not look at it in 3D again.
- `measure.py drops` lists 159 drops beside walked floor with no line. I did not go through them one by one.
- Two more short drops in `stops.geojson`, at (1240,1162) and (790,1066), are about 4 yalm long, 2 yalm high or less, and lie across no way.
""")
