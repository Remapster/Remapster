import json
C=["cartographer","reviewer"]
h=[
{"id":"screens","for":C,"text":"Three southern chambers, centred on (208, 304), (256, 320) and (304, 304), each hold a cross of screens between five columns: four arms of about 3 map units, 0.2 thick, 7 to 8 yalms high. They show in the texture and height pictures, but the preview gives them no wall lines and the game map does not draw them. People walk round them, so they are walls inside the chamber.","applies_to":{"box":[200,297,312,327]}},
{"id":"sealed-doors","for":C,"text":"Five dead ends show a stub of floor with a closed door that is only decoration: (216, 224), (296, 224), (224, 296), (288, 296) and (256, 232). The data names them dummy doors and the door list in the brief does not have them. The wall is closed there. The other small stubs of floor at the middle of chamber sides are niches, not ways."},
{"id":"door-widths","for":["cartographer"],"text":"Corridors and chambers join through short doorways about 2 map units wide. The game map draws most of them as wide as the corridor. In the wall lines the jambs are broken into small pieces."},
{"id":"upper-levels","for":["cartographer","decorator","reviewer"],"text":"All pieces of level 1 and 2 in the brief, also those marked as crossing the floor (P1, P3, P4, P14 and the rest), are cornices, ribs of the ceiling, tops of door frames, columns and screens. Nobody can walk on them and none is a bridge: there is nothing for floor-L1 or walls-hidden."},
{"id":"stairs","for":["cartographer","decorator"],"text":"Twelve straight corridors have a flight of stairs in the middle, 4 yalms high. The floor climbs from -16 in the north and in the dead ends to -12, -8 and -4, and to 0 in the central hall."},
{"id":"columns","for":["cartographer"],"text":"Small closed shapes in the wall lines at (192, 256), (224, 256), (288, 256), (320, 256), (256, 272), (232, 315.6), (232, 324.4), (280, 315.6) and (280, 324.4) are single columns. The central hall also has four low plinths, 0.5 high, with three columns each.","applies_to":{"box":[184,248,328,336]}},
{"id":"pool","for":["cartographer","decorator"],"text":"The round blue-green shape at (256, 240) is a raised basin, about 1 yalm high, between four posts. The marker teleporter_a stands beside it. The game map does not draw it.","applies_to":{"box":[253,237,259,244]}},
{"id":"nothing-lost","for":["reviewer"],"text":"The trim removes ceilings, door lintels and upper walls only. No shape that the game map draws is removed."}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 76/1, Silver Sea Remnants, r0

## Trim

One trim, `halls`. No chamber or corridor lies over another, so one picture shows the whole map.

- **cut** at 3 yalms over the floor: ceilings, door lintels and upper walls.
- **keep** the cross-shaped screens in the three southern chambers. People walk round them, and they are too thin to hide floor.
- **notfloor**, eleven boxes: the pieces of level 1 and 2. They are cornices, ribs of the ceiling and tops of door frames, columns, screens and the four posts at the pool, 3 to 16 yalms over the floor. I looked at several in 3D: they are wall decoration and no stairs lead up. The floor lies at five heights from -16 to 0, so each part of the map needs its own height limit.

## Cover

Passed: 99.9% of the target, 99.8% of all floor. No patch of 20 square map units or more is missing. What stays hidden is a thin rim at posts, door frames and walls.
Without the notfloor boxes, all floor stood at 92%, only because of the cornices.

## Wall lines

111 lines with the default settings. The outline matches the floor and the game map. The jambs at the doorways are broken into small pieces. A longer shortest line (6 yalms) changed little, so the defaults stay. The screens get no line; the handoff says so.

## Feedback and findings

None.

## Unsure

- Whether to draw the screens. The game map leaves them out.
- The five closed doors at dead ends: I take them for decoration from their name in the data and their look. I cannot test that in the game.
""")
