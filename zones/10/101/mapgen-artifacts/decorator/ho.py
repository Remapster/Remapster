import json
H=[
{"id":"no-names","for":["reviewer"],"text":"The map has no labels on purpose: there is no game map, no exit, and no name of a place in the data or the feedback (N-01). The group names in the drawing are working names only.","applies_to":{"box":[372,566,1676,1586]}},
{"id":"drop-arrows","for":["reviewer"],"text":"One red arrow each at the end of the west and the east arm (+8), down to the arena (-8). Half size, so that both fit in the gap of 106 px. The south arm has the same edge but no arrow: the data knows no way up onto it (stops.geojson: top not reached). If the battle places players there, it needs a third arrow at (1024, 918), pointing north.","applies_to":{"box":[940,800,1110,960]}},
{"id":"stairs-under-floor","for":["reviewer"],"text":"The lower flights of both ramps are cut where other floor lies over them: the west one runs only along the north side beside the antechamber (x 517 to 580), the east one stops at the south-east passage (x 1517). No treads are missing there.","applies_to":{"box":[510,1300,1590,1380]}},
{"id":"hall-bottom-choice","for":["reviewer","cartographer"],"text":"I kept the bottom of the great hall as a pit, without arrows. The data has drops from the arena's rim to -40, but no proof that players can really fall there or walk on. An editor who knows the battle should decide between data-pit and data-hole.","applies_to":{"box":[690,566,1358,1234]}},
{"id":"plain-trap-floor","for":["reviewer"],"text":"The 5 by 5 trap panels of the arena are left as plain floor (R-07), and the small columns on the arms, the round opening in the north wall and the pilasters are left out: no game map draws them (T-06).","applies_to":{"box":[901,742,1147,988]}},
{"id":"wall-joint-speck","for":["cartographer"],"text":"Very small: at (1024, 1234) wall-t1a78b and wall-tfb7dd end on each other, and their square ends show as a dark speck in the preview. Letting one of the two run from x 971 to 1077 would remove it.","applies_to":{"box":[1016,1228,1032,1240]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, decorator, 10/101 The Shrouded Maw, r0

No remarks and no findings were open.

## Drawn
- **Stairs**, from the height and texture maps: three flights and a lower flight on each long ramp, two flights in the south-east passage, and the short one up to the dais. Treads hidden under other floor are left out.
- **Drops**: a small red one-way arrow at the end of the west and the east arm, down to the arena.

## Left out
- Labels: no game map, no exits, and nothing names a place.
- Water: the data has none.
- The pattern of the trap panels, columns, pilasters and the round opening in the north wall: no game map draws them.

## Unsure
- Whether players ever stand on the south arm. If they do, it needs an arrow too.
- Whether players can fall to the bottom of the great hall (-40) and walk on. It stays a pit.
""")
