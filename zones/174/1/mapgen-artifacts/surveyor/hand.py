import json
C="cartographer"; R="reviewer"
h=[
{"id":"terrace-over-lower-way","for":[C,R],"text":"The upper terrace (about 20 to 23 yalm) ends in a lip over the lower way (about 9 to 11 yalm). tunnel shows the terrace whole: its edge is the arc the game map draws. under-terrace has the lip taken away: the rock at the foot, where the lower way ends, lies up to about 8 map units south of the arc at the east end. The lower floor and its walls there run on under the terrace.","applies_to":{"box":[247,238,266,249]}},
{"id":"two-levels-one-loop","for":[C,R],"text":"The lower way does not end in the east: a sloping way climbs from it south and west to the terrace. The game map leaves out this loop, and the way north-east to map 174/2. Both are walkable floor.","applies_to":{"box":[264,192,325,278]}},
{"id":"lower-trim-ends","for":[C],"text":"under-terrace is only for the lower floor. Where its picture stops on the climbing way, south of v 256, the cut ends the picture, not a wall. Take that part from tunnel.","applies_to":{"box":[278,254,294,276]}},
{"id":"boulders","for":[C,R],"text":"Three large boulders with smaller ones between them lie across the north hall. Both trims keep them whole. Their tops are marked as not floor; the sand under them, 1.2 % of the floor, stays hidden. The wall lines trace them as one line from side to side, but the hall is one floor that goes on north to map 174/2: do not close it with a wall. The game map draws no boulders.","applies_to":{"box":[246,200,266,215]}},
{"id":"fence","for":[C,R],"text":"The thin dark line on the terrace's edge is a low fence of posts and rope, no wall. It stands along the drop.","applies_to":{"box":[248,239,264,250]}},
{"id":"exit-before-floor-ends","for":[C,"decorator",R],"text":"The zone line to Western Altepa Desert is at (256, 292), but the floor runs on south to (272, 336), where the data stops at a straight edge. The game map draws the tunnel to about v 331 and its arrow below that. The straight edge at u 272 is no wall.","applies_to":{"box":[248,290,273,341]}},
{"id":"removed-shapes","for":[R],"text":"The trims remove the cave ceiling and the overhang of the walls, none of which the game map draws. under-terrace also removes the terrace, which tunnel shows."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 174/1, Kuftal Tunnel, r0

There were no remarks and no findings.

## Trims

- **tunnel**: the whole map. A cut 2 yalm over the floor removes the cave ceiling and the overhang of the walls. The upper terrace stays whole up to its edge, as on the game map. 98.75 % of its target shows.
- **under-terrace**: the lower way, with the lip of the terrace cut away, so that the floor and rock under it show. 99.96 % of its target shows.

The cover passes: 98.8 % of the whole floor shows.

## Choices

- The first try, one trim with a cut at 4 yalm, showed 94.5 % and cut the lip off the terrace. That is why there are two trims and a lower cut.
- Three boulders in the north hall are kept whole. Their tops are marked as not floor. The sand under them is nearly all that stays hidden in tunnel, and under-terrace leaves it out of its target.
- Two small flat spots on top of rock bulges in the walls, at (279, 228) and (265, 260), are marked as not floor.
- "Floor no picture shows" lists one patch, at (262, 212): the floor at one of these boulders.
- The wall lines were previewed with the default settings. The line along the terrace's edge follows the game map's arc.

## Unsure

- Boulder tops: the data says players reach them. They are treated as rocks, not as floor. If they are the only way over the row, the row matters more to players than the map will show.
- The zone line to Western Altepa Desert lies about 45 map units north of where the floor ends. The game map draws the tunnel on past it, so it stays in the target.
""")
