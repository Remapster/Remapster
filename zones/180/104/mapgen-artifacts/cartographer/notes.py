import json
b=lambda *a:{"box":list(a)}
DR=["decorator","reviewer"]
json.dump([
{"id":"corridor-piers","for":DR,"text":"The corridor's 12 piers stand only about 9 px (0.5 yalm) out of the wall, so they are left out on purpose and both walls run straight (W-07). The outer traced lines are the moulding in the wall and are left out too. The walls run on unbroken beside the steps.","applies_to":b(725,920,1665,1306)},
{"id":"arena-wall-line","for":["reviewer"],"text":"In the arena the wall stands on the outer traced line, behind a low bank of up to 0.5 yalm that people can step onto; there the wall rises 1.5 yalms. In the corridor it stands at the foot of the bank, as the bank is only about 10 px wide there and the wall bulges over it.","applies_to":b(388,733,755,1097)},
{"id":"three-pillars","for":DR,"text":"The three bays that push into the arena are thick stone pillars grown into its wall. The floor data has floor inside them, but it is sealed in stone: the land outside is right there.","applies_to":b(390,785,710,1096)},
{"id":"east-door","for":["decorator","reviewer","editor"],"text":"The corridor ends at a double door of stone, shut in the 3D shapes, with nothing modelled behind it. It is drawn open, because the exit to Ru'Aun Gardens (z506) faces it and no other way out exists. The zone line itself lies about 10 yalms before the door. The piece in context behind the door is only the short way on, marked covered because the door and its arch lie over it. In the preview the exit's name lies over this opening: please move name and arrow clear of it.","applies_to":b(1630,1220,1710,1312)},
{"id":"arena-platform","for":["decorator"],"text":"A low round platform of 12 sides, 0.4 yalm high, about 200 px across, middle at about 570,915, with two broad steps between two rails on its east side (box 655,920 to 713,983). It has no line in the drawing, as it is no drop; it would make a good landmark.","applies_to":b(468,812,714,1018)},
{"id":"corridor-steps","for":["decorator"],"text":"Two flights of low steps across the whole corridor, climbing to the east. Edges from the north wall to the south wall: 1234,1087 to 1209,1166; 1252,1093 to 1226,1171; 1270,1098 to 1243,1177; then 1322,1115 to 1297,1194; 1340,1121 to 1314,1199; 1358,1127 to 1331,1205. The plan is plain floor there.","applies_to":b(1205,1085,1362,1208)}
],open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# La'Loff Amphitheater, map 180/104, round r0

There were no remarks and no findings. The zone has no game map for this map, so shapes come from the texture and height maps and the 3D view.

## Drawn
- The arena: its wall with the three stone pillars grown into it, as one closed rim that opens only to the corridor.
- The corridor to the east, with straight walls on both sides, up to the stone door.
- The exit to Ru'Aun Gardens: open at the door, with a short way on behind it.

## Moved or left out on purpose
- The corridor's piers (0.5 yalm deep) and the moulding lines behind the wall are left out; the walls run straight (W-07).
- The walls are closed beside the two flights of steps, where the traced lines have gaps.
- The straight lines across the backs of the three pillars are left out, and so is the sealed floor inside them.
- Where the corridor meets the arena, a nook about 1 yalm across on each side is squared off.
- The round platform has no line: it is 0.4 yalm high. The decorator can draw it as a landmark.

## Unsure
- The stone door is shut in the 3D shapes, and nothing shows it opening. It is drawn open, as the only exit faces it. The zone line lies about 10 yalms before it, so players may leave before they reach the door.
- The piers give the corridor its rhythm. If the editors want them, they can come back from the traced lines.
""")
