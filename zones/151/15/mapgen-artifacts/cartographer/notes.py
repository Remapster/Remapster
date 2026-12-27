import json
h={e['id']:e for e in json.load(open('out/handoff.json'))}
h['trapdoor-room'].update(meant=True,text="The closed octagon is a sealed room at -24 over the north end of the low corridor (-40). The game's map leaves it out. It is on floor-L1 as floor with walls, no longer a room outline: the brief lists no room here. Its only door, _47d, is a trapdoor in its floor, so the walls have no gap; the floor stays plain there, with no hole mark (R-07). The corridor under it runs on to y 1056 and is dashed there. Its walls have full strength; if nobody can get in, F-03 would halve them.")
h['pool-hole'].update(text="The round gap in the floor of the big hall, centre (1024, 1088), radius 14, is the pool the brief lists at -23.73. It has no line now: the edge of a basin inside the floor is the decorator's (S-04). It needs the water and its edge, or bare paper shows. It is water, no hole or pit. The game's map draws plain floor. The stone rim outside it is about 1 yalm high. The chest marker at (1033, 1096) falls inside the circle by the data.")
h['altar-way'].update(text="The way west of the zone line at x 887 now ends at x 839, a short piece as E-02 asks; it went on to x 768 before. The game's map fades it out near x 880. It is marked as not covered: only the corridor's own ceiling lies over it, as over the corridor before it, so its sides are solid.",applies_to={'box':[836,1238,888,1258]})
h['open-ends'].update(text="The corridors at (864, 704) and (1248, 1344) go out into the open on other maps of the zone. The 36 px past each end only give the fade and hold map_i and map_j. The data has no floor there on this map.",applies_to={'box':[856,700,1256,1348]})
h['hall-edge']={"id":"hall-edge","for":["decorator","reviewer"],"applies_to":{"box":[970,1034,1078,1142]},"text":"The walls of the big hall are meant to be wavy: they follow the foot of the bulging stone wall, as the game's map does. The waves are rounder than in the last drawing, which had sharp points."}
json.dump(list(h.values()),open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Castle Oztroja, map 151/15: cartographer, r0

Run for the regeneration ticket: bring the drawing to the style guide of today. No feedback and no findings for the cartographer.

## Changed
- **Trapdoor room**: its floor is on level 1 now, as the brief has it, with walls in place of the thin brown outline. The corridor below ends at y 1056 under it, dashed there.
- **Pool**: its edge line is taken out, as the decorator draws it (S-04). The floor stays open there for the water.
- **Way to the Altar Room**: cut from about 120 px to 48 px past the zone line (E-02), and marked as not covered. In 3D only the corridor's own ceiling lies over it.
- **Passages** at (864, 704) and (1248, 1344): the piece past the edge is 36 px, was 28 px; E-02 asks for at least 32.
- **Big hall**: the wavy wall is drawn again with round waves, placed by the texture map. The old one had sharp points.
- **Walls**: lines that met end to end are one line now, which takes away small bumps.
- The styles in the file are those of today's tokens.

## Holes and pits
None on this map. The pool is water, the trapdoor is a lid in the floor (plain floor, R-07), and the closed square at (900, 1148) is solid ground between corridors.

## Kept on purpose
- The four square rooms as octagons inside their ledges; small pilasters left out.
- The 5.9 yalm drop in the east side of the ring, which the game's map does not show.
- No lines for the four posts in the hall, the pool's rim or the statue's dais. `svgq finish` still lists these drops, and the trapdoor's and three small doors with no opening of their own.

## Unsure
- **Ground**: the floor looks like trodden earth between walls of rubble stone. It stays laid floor with straight walls, as the game's map draws it. Whether the other maps of the zone do the same was not checked.
- **Trapdoor room**: no way in was found in 3D, only the trapdoor. Its walls have full strength, as it is not certain that players never get there. If they do not, F-03 asks for paler lines.
- **Chest marker** at (1033, 1096): it falls inside the pool.
''')
