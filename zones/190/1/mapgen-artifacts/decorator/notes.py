import json
json.dump([
{"id":"jugner-arrow-east","for":["reviewer"],"text":"exits.json and the brief give the exit to Jugner Forest as 180 degrees (west). The drawn way runs on to the east and the game map's arrow and name are east of it, so the arrow points east. The generated direction is wrong.","applies_to":{"box":[1489,520,1895,575]}},
{"id":"two-east-ronfaure","for":["reviewer"],"text":"The game map prints East Ronfaure once between its two arrows. The two exits are 304 px apart, over the 160 px of E-05, so each has its own name.","applies_to":{"box":[755,400,1310,626]}},
{"id":"decor-not-on-game-map","for":["reviewer"],"text":"Not on the game map, drawn from the data because they help people find their way: the tomb and the gravestone on their plinths, the pillars of the two chambers, and five trees that stand inside the walls (T-01, L-09). Three of the trees are giant trunks. Each symbol is centred on its trunk; the south one is moved about 14 px south, to keep clear of the walls.","applies_to":{"box":[818,674,1472,1312]}},
{"id":"stairs-under-courts-left-out","for":["reviewer"],"text":"The lower part of the three court stairs runs under the court and has no treads (F-08); only the part open to the sky has them. The corridors to the south court are stepped all the way; their treads are drawn 5 px apart, the real ones are about 3 px.","applies_to":{"box":[850,730,1290,1180]}},
{"id":"platform-no-label","for":["reviewer","cartographer"],"text":"The platform over the way to map 190/2 has no label: the game map prints none, and E-04 says that nothing on a map tells which map a passage leads to.","applies_to":{"box":[945,1233,972,1260]}}
],open("out/handoff.json","w"),indent=2)
open("out/report.md","w").write("""# Decorator, map 190/1, r0

No feedback and no findings.

## Done

- **Labels**: the game map names only the exits: East Ronfaure (twice, one for each exit) and Jugner Forest. The arrow to Jugner Forest came as west; it now points east, as the way and the game map do.
- **Stairs**: the open part of the three court stairs, both stepped corridors to the south court, and the low steps inside the doorways of the two chambers.
- **Landmarks**: the tomb in the tomb chamber and the gravestone in the south court.
- **Decorations**: the pillars of the two chambers and five trees that stand inside the walls.
- **Water**: the map has none.

## Unsure

- The tomb, gravestone, pillars and trees are not on the game map. They come from the data and can go if the editors want the map plainer.
- The south court's great tree stands in a gap hardly wider than its symbol. The symbol is about 14 px south of the trunk.
- More trees stand inside the courts, and many outside the walls. They are left out, so that the small courts stay readable.
- The game map has one East Ronfaure for both arrows; E-05 led to two.
- The platform over the way to map 190/2 has nothing that explains it (E-04).
""")
