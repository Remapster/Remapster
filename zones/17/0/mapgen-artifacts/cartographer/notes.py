import json
h=[
{"id":"platform-sides","for":["decorator","reviewer","editor"],"text":"The two stone platforms stand 1.0 to 1.1 yalm above the arena floor. People get up only by the steps. Their sides have no line, by W-05: a platform up to about 1.5 yalms has one only where the game map draws one, and this map has no game map. The laid floor colour shows their shape. The drops check lists these four sides for that reason. Editor: if you want the ledges, they are the traced lines wall-t7b847, wall-t9a691 and wall-tfdaab, open at the steps.","applies_to":{"box":[912,733,1136,1315]}},
{"id":"stairs-north","for":["decorator"],"text":"Four steps across the whole width between the two cheeks of the north platform, x 979 to 1069, y 823 to 845, going up to the north. The floor is plain there.","applies_to":{"box":[979,823,1069,845]}},
{"id":"stairs-south","for":["decorator"],"text":"Four steps between the cheeks of the south platform, x 979 to 1069, y 1203 to 1225, going up to the south. The floor is plain there.","applies_to":{"box":[979,1203,1069,1225]}},
{"id":"pillars","for":["decorator","reviewer"],"text":"Four real pillars, about 22 px square and 29 yalm high, at (957,733), (1091,733), (957,1315) and (1091,1315), in the line of the end walls. They are under 9 square yalms, so they are no holes in the floor and have no wall outline (W-08). They could be drawn as landmarks.","applies_to":{"box":[946,722,1102,1326]}},
{"id":"north-door","for":["decorator","reviewer","editor"],"text":"The north door _0h0 is open, as wide as the door in the data, with a short way behind it that fades. In the data that way runs on to (1024,464) and stops in empty space, with no exit or passage listed. Question for the editor: do players ever walk through this door, and should the way be shown, or closed with a wall at the door?","applies_to":{"box":[988,620,1060,733]}},
{"id":"rim","for":["reviewer"],"text":"The side edges follow the ragged sheet of growth in the texture map, without its small tufts. The unseen walls of stops.geojson stop people up to about 40 px inside it; the strip between is floor nobody walks, drawn as floor (F-02). The short unseen wall at (1052,1095) to (1078,1100) is left out: it lies on open, level floor beside the waist.","applies_to":{"box":[830,733,1220,1315]}},
{"id":"high-walls","for":["decorator","reviewer","editor"],"text":"The high brick walls and towers that stand apart from the floor, over empty space, and the two halls without floor to the west and east are left out: they touch no floor, and T-06 has nothing invented round an arena. Only their parts across the north and south ends are drawn. Editor: say so if you want them on the map.","applies_to":{"box":[232,720,1816,1328]}},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Spire of Holla, map 17/0: cartographer, round r0

There were no remarks and no findings.

## Drawn
- The arena floor as natural ground, its edge taken from the texture map and made simpler. The strip outside the unseen walls is floor too.
- The two stone platforms as laid floor, and straight built walls across the north and south ends.
- Openings at the exit z0h0 (south) and the door _0h0 (north), each 72 px wide, with a short way behind that fades out.

## Left out on purpose
- Lines along the platform sides (1.0 to 1.1 yalm high), by W-05. `svgq.py finish` lists these four drops, and nothing else.
- The pillars' outlines: too small for a wall (W-08).
- The high walls and towers over empty space, and the two halls without floor.
- The two large floors past the exit in the data: the pictures show nothing there.
- The wide parts of both platforms behind the end walls. Only the way through is drawn.
- The short unseen wall at (1052,1095) to (1078,1100), on open floor.

## Unsure
- Whether the platform sides should have ledge lines. W-05 goes by the game map, and there is none.
- Whether players ever pass the north door. The data does not say.
- Whether the high walls belong on the map.
- The width of the south opening: 72 px, set to match the north door. The way behind it is 44 px wide.
""")
