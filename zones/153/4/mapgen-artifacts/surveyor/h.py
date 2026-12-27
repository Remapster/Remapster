import json
A=["cartographer","reviewer"]
def r(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
 r("one-storey",A,"The map is one storey: no way crosses over another. All level 1 pieces of the brief (P23 to P246) are ledges and root tops in the walls. None is a bridge, so floor-L1 and walls-hidden can stay empty.",[212,153,304,336]),
 r("north-drop",["cartographer","decorator","reviewer"],"A rock ledge about 4 yalm high runs diagonally across the north crossing, from about (251,221) to (262,228). The north-east side is the upper one (-4.8: the ways to the north chamber's east mouth and to Dragon's Aery), the south-west side the lower one (-8.8). It is a real drop and needs its line across the whole way. People can go down but not up: the way back up is round by the west tunnel and the north chamber. The traced line there is right.",[250,219,264,230]),
 r("south-drop",["cartographer","decorator","reviewer"],"The same at the south crossing: a rock ledge about 4 yalm high from about (252,250) to (259,259). The north-east side is the upper one (-7.9), the south-west side the lower one (-11.8). The way back up is round by the south-east chamber. The traced line there is right.",[250,248,261,261]),
 r("game-map-differs",A,"The game map draws neither the tunnel to Dragon's Aery (the whole north-east arm) nor the second, eastern tunnel between the north crossing and the north chamber, and it shows no ledge at the crossings. The data has all of them, so they are drawn.",[250,153,304,232]),
 r("north-chamber-wall",["cartographer"],"The north wall of the north chamber has no traced line between about (232,160) and (246,160). The wall is there: close it along the edge of the floor.",[230,156,248,163]),
 r("east-nook",A,"The narrow dark strip going north from the east end of the south-east chamber is a steep blind gully (-7 up to about -3), not an exit. The wall closes round it; it has no traced line north of about y 285.",[299,276,304,287]),
 r("wall-ledges",A,"Ledges, hollows and root tops high in the walls of the north chamber, both crossings and the south-east chamber count as no floor: they lie 3 to 20 yalm over the floor below and nobody gets up there. Small pale scraps at the edge of the picture are remains of tree trunks and roots, not floor and not walls.",[215,154,304,304]),
 r("open-ends",A,"Two ends are straight because the data was cut there, and stay open: the south end at (256,336), the passage to 153/3, and the north-east end at (304,160). The zone line to Dragon's Aery lies before that end, at (287,170); the floor beyond it is the way past the exit, and the zone's data has nothing after x 304. The south tip of the south-east chamber at (287,312) is a closed dead end.",[252,153,304,337]),
 r("removed-shapes",["reviewer"],"The trim removes the ceilings, the trees and the hanging roots. The game map draws none of them, and no shape it draws is removed.",[212,153,304,336]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report of the surveyor, 153/4 The Boyahda Tree, r0

## The trim
One trim, `tunnels`: the map is one storey, and no way crosses over another.

- `cut` 2 yalm over the floor takes the ceilings away. At 3 the overhanging tunnel walls still hid floor (97.3%), so the cover failed.
- Four `notfloor` operations: ledges, hollows and root tops high in the walls of the south-east chamber, the two crossings and the north chamber. They lie 3 to 20 yalm over the floor below. With them counted as floor, loose pieces of wall stood in the picture.
- Wall lines: the default settings. `waist_yalm` 0.6 was tried and gave more loose ends.

Cover: passed. 99.9% of the trim's target and 99.5% of the whole floor are visible; "Floor no picture shows" is empty.

## Remarks and findings
None in this round.

## What the map shows
- A ledge about 4 yalm high crosses each of the two crossings (`north-drop`, `south-drop`). The game map does not show them.
- The game map leaves out the north-east arm to Dragon's Aery and the eastern tunnel to the north chamber (`game-map-differs`).

## Unsure
- That the two ledges can only be gone down is read from the heights and the 3D views; it was not tried in the game.
- That nobody gets up to the wall ledges is judged the same way.
- `east-nook`: the data counts this steep gully as floor. Whether people can walk up it is not certain; it stays on the map.
""")
