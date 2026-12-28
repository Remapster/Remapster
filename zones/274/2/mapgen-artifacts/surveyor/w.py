import json
B=lambda *b:{"box":list(b)}
C=["cartographer"];R=["cartographer","reviewer"]
h=[
{"id":"lift-shaft","for":R,"text":"The square in the middle is an open shaft with four lifts (me1_elv01), one at the end of each corridor. The game's data has no floor for the lifts or the shaft, so the walkable floor stops at the sills; the picture shows the platforms at about -99.5, level with the corridors at -100. The game map draws the shaft as a square with the four corridors running into it. The corridors are open to the lifts: the wall lines the preview draws across the four corridor ends are not walls. The dark strips and small ledges round the square are relief on the shaft wall, no floor.","applies_to":B(244,244,282,282)},
{"id":"diamond-pits","for":R,"text":"The dark red cross in the middle of each of the four diamond halls is a pit about 4.5 yalms deep in the picture, but the game's data has flat walkable floor over it at -110: people walk across. The wall lines traced round its arms are no walls or drops for people. One of four; the others are at the same place in the halls at (199,263), (327,263) and (263,327).","applies_to":B(256,192,270,206)},
{"id":"corridor-skirting","for":R,"text":"The long thin pieces the brief lists as 'Floor behind a door' (about 155 to 190 square yalms each, two along each such corridor) are the sloping skirting at the foot of the corridor walls, not rooms or back passages. The corridor between them is the way people walk. Draw one corridor with two walls and no room outline."},
{"id":"wall-foot-stubs","for":C,"text":"The narrow dark strips that stick out of the halls' corners into empty land are the ends of the plinths along the hall walls, about 1 yalm high, running on behind the walls. Nobody reaches them. No floor and no wall belongs there. They are at the corners of all square and long halls."},
{"id":"hall-dividers","for":R,"text":"Each of the four long inner halls, round (208,199), (327,207), (199,319) and (319,327), is parted in the middle by a real wall from side to side with one door in it (rieve_colonization in the brief). In the picture only the plinths at the wall's foot are left, as two pairs of strips with the door between them. The game map draws no such wall. The box is the one at (327,207).","applies_to":B(323,196,331,218)},
{"id":"ceilings-not-floor","for":["reviewer"],"text":"The large patches in 'Floor no picture shows', at -44 and -74 over the halls and -90 over the tips of the diamond halls, are the tops of ceilings and beams. Nobody reaches them and the game map draws nothing there. The trim removes them."},
{"id":"gamemap-fit","for":R,"text":"The brief found no shift for the game map. Side by side by eye its halls, corridors and shaft lie on the data without a shift, to within a few map units. All its halls, round chambers and corridors show in the trim; none was removed."}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 274/2, Outer Ra'Kaznar, round r0

## The trim
One trim, `halls`. No floor people reach lies over other floor, so one is enough.

- `cut` above 3 yalms: takes the ceilings and upper walls.
- `notfloor`, twice, on the relief of the central shaft's walls, below and above the lifts. Those ledges counted as floor and pulled the cut down, which took away the sill at the east lift. Now the four sills look alike.

The cover passes: 99.97% of the target, 99.88% of all reached floor. What stays hidden is mostly under the four doors in the inner halls, less than 1 map unit deep.

## Floor no picture shows
The large patches are the tops of ceilings and beams, which nobody reaches (`ceilings-not-floor`).

## Remarks and findings
None this round.

## Unsure
- The data has no floor for the four lifts and the shaft (`lift-shaft`). How to draw them is for the cartographer; the game map shows a plain square.
- The brief lists no exits and no passages. Whether the lifts lead to another map of the zone was not checked. The markers `zone` and `map_from_*` lie near them.
- The far west chamber at (103,263) has something at its west end, and the east hall an alcove at (397,263) that nobody reaches. Neither was looked into further.
- The wall lines keep the default settings. They have many short strokes in the diamond halls and at the plinths, for the cartographer to cut.
""")
