import json
C=["cartographer","reviewer"]
def px(p): return ' '.join(f"{round(x*4)},{round(y*4)}" for x,y in p)
ledge=[(246.4,237.2),(246.4,238.4),(246.8,239.2),(248,240.4),(249.7,242.2),(251.2,242.9)]
shore=[(247.1,219),(247.3,220),(248.2,220.9),(248.8,222.2),(248.2,223.2),(248,224.8),(248.5,226.1),(249.3,226.4),(250.3,226.5)]
rock=[(250.3,226.5),(252,225.5),(253,224.5),(253.6,223.6),(253.2,222.5),(252.4,221.9),(251.8,220.2),(251.2,219.5),(250.3,219.2),(248.2,219.1),(247.1,219)]
shelf=[(261.5,253.7),(262.3,255.2),(262.3,256),(261.5,257.7),(261,260),(261.1,260.5)]
h=[
{"id":"fork-ledge","for":["cartographer","decorator","reviewer"],"text":"A ledge crosses the fork, and the wall lines do not have it: no tracing setting gives it. The south-west side (the passage to 68/7 and the dead end south) lies at -33 yalm, the north-east side at -36.3. The drop is about 3.5 yalm along its whole length, with no ramp, so it seems to work one way only, from the south-west down to the north-east. Its line in px: "+px(ledge),"applies_to":{"box":[245,236,252.5,244]}},
{"id":"pool","for":["cartographer","decorator","reviewer"],"text":"The dark ground east in the north chamber is the bed of a pool, not floor; the game map draws it as water. mg extract water finds no water from above, though the brief lists it. The bank is at -35.8 yalm, the bed at -37.5 to -39.4. The wall lines have neither its shore nor the rock wall round its east side. Shore in px: "+px(shore)+". Rock wall in px: "+px(rock)+". The thin shapes over it are roots and water plants.","applies_to":{"box":[247,218.5,254,227]}},
{"id":"cave-shelf","for":["cartographer"],"text":"The cave has a low, sloping shelf along its west wall, at -32.5 to -30 yalm over a floor at -33.7. It is floor of the cave, and the wall stands behind it. Its edge is a step of 1 to 2 yalm without a line of its own; in px: "+px(shelf)+". The game map draws no edge there.","applies_to":{"box":[259.5,253,262.5,261.5]}},
{"id":"not-on-game-map","for":C,"text":"The game map leaves out two ways that have real floor: the passage west to 68/7, cut straight at px x 960 and to be left open, and the dead end south of the fork, closed by rock and roots at px 992,1003.","applies_to":{"box":[239.5,237.5,250.5,251.5]}},
{"id":"way-past-exit","for":["cartographer","decorator","reviewer"],"text":"The exit to Wajaom Woodlands is at px 1024,1152, where the game map lets the tunnel fade out. The data's floor goes on past it, east and then north, to a straight cut at px y 1120. That is the way past the exit, not a second way of this map. The cut is open; no other map of the zone joins it.","applies_to":{"box":[256,279.5,268,291]}},
{"id":"ceiling-pieces","for":C,"text":"The upper floor pieces in the brief (levels 1 and 2, bridges and bars such as P29, P28, P5 and P10) are no floor and no bridges: they are the back of the tunnel's rock ceiling, 8 to 11 yalm over the floor. Draw none of them and no walls-hidden under them. The map has one storey.","applies_to":{"box":[239.5,217.5,269.5,292.5]}},
{"id":"removed-shapes","for":["reviewer"],"text":"The trim removes the rock ceiling and what hangs from it. The game map draws none of that; every shape it draws is still there."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Aydeewa Subterrane, map 68/6: survey, round r0

One trim, `tunnel`: a single cave tunnel under a rock ceiling, with no floor over other floor.

## What is removed

- `cut` 3 yalm over the floor: the rock ceiling. Floor and ceiling are one object, so nothing could be dropped by name.
- `cut` at -32 yalm over the pool in the north chamber: the first cut left ceiling standing over its north-east side, as only water lies under it.
- 10 `notfloor` boxes: the back of the ceiling, which the data counts as floor (levels 1 and 2 of the brief). It takes ten because the tunnel climbs from -37 to -1 yalm; each box begins above the walked floor of its stretch.

## Result

The cover passes: 99.7 % of the target, 99.4 % of the whole floor. No floor is missing from the picture. What is still hidden are slivers under leaning walls. The unreached floor in the cover is the bed of the pool.

The wall lines keep the default settings. Ten other settings were tried; none brought the ledge at the fork, so its position is in the handoff (`fork-ledge`), and so are the shore and east wall of the pool (`pool`).

## Remarks and findings

None on this map.

## Unsure

- The ledge at the fork: from the heights it can only be passed downwards, from the side of 68/7. This was measured, not seen in the game.
- The way past the exit: the data has much more floor there than the game map draws. It stays in the trim; how much of it is drawn is for the cartographer.
- The pool: the brief finds water, `mg extract water` does not. The game map shows water, so the handoff calls it water.
""")
