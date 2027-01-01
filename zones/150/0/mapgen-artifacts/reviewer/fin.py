import json
p="out/review-delta.json"
d=json.load(open(p))
d["summary"]="All three caves are whole, every tunnel is open and the five exits to Davoi have their signs. The ticket's four points are carried out: three pillars, the red arrow and the tube's fill are right, and the altar is in place but for a short end. One small thing is left: the southwest half of the broken tube is drawn as if people could walk in."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed: the three stalagmites are round closed outlines of their true size, with bare paper inside",
 "decorator:ticket-2026-12-31":"followed: the arrow is clear of ledge and wall, the altar stands in its place with its southeast end a little short, and the tube's fill reaches its lines"}
c=d["coverage"]
c["E-6"]="chamber wall whole, crystals in place; the southwest half of the tube is drawn open with floor inside, but nobody gets in: raised"
c["G-11"]="tunnel turns east, both walls whole; clean"
c["H-11"]="tunnel to exit z466 open to its end, with its sign; clean"
d["new"]=[{"role":"cartographer","cell":"E-6/d4","box":[668,802,704,833],"ids":["wall-2","wall-3","floor-1"],"severity":"low","category":"wrong",
 "title":"The southwest half of the tube looks open, but nobody gets in",
 "text":"wall-2 and wall-3 leave the east end of the tube open, about (698,803) to (701,811), with floor inside. reachable.geojson leaves the whole inside out (the brief: 240 square yalms at E-6, out of reach), and its edge runs across the mouth at about (699,804) to (702,807). The 3D view from (712,800) shows a flag pole and a broken piece in the narrow mouth, and behind them a net of hexagons that fills the tube from side to side. Both halves are built alike, and the northeast half is already closed with bare paper inside. Right is the same here: join the east ends of wall-2 and wall-3 in a blunt nose and take the floor out of it. The handoffs tube-southwest and tube-halves say that people can walk in and need the change too; the decorator then gives this half the paper fill of tube-northeast. If you have proof that people get in, say so and leave it."}]
d["changes"]=[
 {"id":"F001","status":"fixed","why":"wall-t2a82c, wall-t54830 and wall-tf62e0 are round closed outlines, 9 to 10 px wide, and lie on the pillars of the height map; paper inside"},
 {"id":"F002","status":"fixed","why":"at zoom 8 the head stands in the middle of the low side with free floor to the ledge and the wall, and the short tail ends on the high side clear of the tunnel's walls"},
 {"id":"F003","status":"accepted","why":"the north and west corners lie on those of the texture; the southeast end is about 3 px short so that the outline does not touch the south wall, which the finding allowed for"},
 {"id":"F004","status":"fixed","why":"at zoom 8 no strip of floor shows between the fill and its lines, and the lines keep their width"}]
json.dump(d,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Report, review r0 of 150/0 (regeneration ticket of 2026-12-31)

All 26 cells were looked at. The ticket's four points are on the map: F001, F002 and F004 are fixed, F003 is accepted. There is one new finding, low, for the cartographer: the southwest half of the broken tube (E-6) is drawn open, but nobody gets in.

## Routes

- z464 to the northwest chamber: G-7, F-7, F-6, E-6. The way between the two halves of the tube is clear. The open southwest half looks like a nook people can enter: raised.
- z468 to the crossing, the north chamber, the blind way and the altar: I-8, H-8, H-7, I-7. Every opening is one; the blind way ends in rock, as on the game map.
- z466 to the south chamber and by both tunnels of the loop to the crossing: H-11, G-11, G-10, H-9, G-9, G-8, H-8. Nothing raised.
- z462 to the east hall, the ledge, the north chamber and z460: J-9, J-8, J-7, J-6, J-5, K-5, K-6. The ledge and its arrow show that the way goes north only. K-7 and K-8 are the hall's east side.

## What the checks flag, and why it is no finding

- reach calls z460, z462 and z464 not reachable. The three caves do not join in the data or on the game map.
- drops lists 39 places with no line, most of them about 1 to 2 yalm high and all short. They are the foot of the rock walls and plants; the plants were checked in 3D in the review of 2026-12-27, not again now. The one drop in the stops data is the drawn ledge.
- decor-check names tube-northeast: the fill laps over its line on purpose (F004).

## Unsure

- The southwest half of the tube. That nobody gets in comes from a simulated walker. The 3D view shows a pole, a broken piece and a net in the tube, which fits, but nobody has tried it in the game. The review of 2026-12-27 left this half as it was.
- The floor is lighter in the tunnel to z464 (F-7, G-7) and not in the last bends of the other exits, though those are about as high. My reading is that only z464 has enough floor above the first step of tone before its exit. I did not check this in compose, and raised nothing.
""")
