import json
H=[("leaders-over-rings",["reviewer"],"The leaders cross both outer rings, and some the arc or a platform. The game map prints these names outside the rings with leaders over them, so N-03 stands against the one line of N-11.",{"box":[230,840,1780,1700]}),
("upper-jeuno-grid",["reviewer"],"The descenders of Upper Jeuno touch the grid line y 1472. Between the gate's south wall (y 1426) and that line are 46 px, and the name needs 50 with no wall crossed. It stands where the game map prints it.",{"box":[897,1430,1151,1481]}),
("obelisk-not-fountain",["reviewer","cartographer"],"What the brief calls the court fountain is a stone obelisk on a dry eight-sided plinth, as mg view shows. It is drawn so, with no water.",{"box":[1010,1151,1038,1179]}),
("gold-over-walls",["reviewer"],"By R-06 the gold covers the auction house wall at x 774 with the inner ends of its two niches, the south wall of the lifts, and the closed south front of the palace has no door gap. This goes before the older F001.",{"box":[752,1000,784,1098]}),
("pillars-true-place",["reviewer"],"Six small pillars stand at their place in the texture (M-03). The game map has five, some of them elsewhere. A seventh in the pit at (1085, 1071) is left out: the game map has none there and it would lie on the court's wall.",{"box":[831,611,1156,1319]}),
("short-corridor-stairs",["reviewer"],"The short flights at y 703-715 and y 934-944 lie nearly whole under the hall and its south bar, and the one between the hall's benches is inside a building. None is drawn (F-08).",{"box":[1002,700,1046,948]}),
("green-beds",["reviewer"],"The planted beds have the vegetation colour, which the game map does not use for them, to show why nobody walks there (L-03, M-04).",{"box":[874,615,1200,1309]})]
json.dump([dict(id=a,**{'for':b},text=c,applies_to=d) for a,b,c,d in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 243/0, round r0

No findings and no feedback this round. No water shows on this map.

**Drawn**
- Gold (R-06): the palace in three parts, the two side rooms of the hall, the auction house's counter building, the south part of the lifts.
- Landmarks: the obelisk on its plinth in the lower court, and six small pillars in the ring.
- Decorations: the beds of the palace court, seven beds round the plaza and in the auction house, and the curved step before the auction counter.
- Stairs: nine flights, all checked in the height map.
- Labels: the seven names of the game map besides the title, and the exit arrows. Quadrangle moved to the street north of its printed place and one type smaller, as the walls of the court lie under the printed one.

**Kept from earlier runs**
- F002: the palace court has its beds.
- F008: the Upper Jeuno arrow is in the exit passage, the name just below.
- F009: the auction house leader ends at (780, 1050), on the floor.
- F010: Residential Area stands east of the rings, off every wall, its leader on the lifts. The small blue arrow of E-07 is back and touches no line.
- F001 is not kept as written: R-06 now asks for plain gold with no rooms or door gaps. The gold ends on the court's wall.

**Unsure**
- The Upper Jeuno name touches the grid line y 1472 with its descenders; there is no room for it at 48 px without that or a wall.
- The leaders cross the rings, as on the game map, so more than one line (N-11).
- The beds are green; the game map leaves them plain.
- The gold on the lifts covers the last 13 px of floor before the exit.
- The game map has a line at x 896 in the block south-west of the plaza. It is left out, as it would run 3 px beside the outline of room 434.
''')
