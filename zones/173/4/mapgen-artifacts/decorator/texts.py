import json
json.dump([{"id":"F001","reply":"fixed","text":"The decor has no fill of its own in the pits any more: chasm-north and chasm-south were already gone from decor.svg when this round began, and I added nothing in their place. compose now fills both pits from the data-pit mark on wall-1 and wall-2 (W-12). In the preview at zoom 6 the dark fill meets the line all round both pits, with no pale gap and no lighter patch on the line.","changed":["chasm-north","chasm-south"]}],open('out/replies.json','w'),indent=1)
json.dump([
{"id":"chasm-fill","for":["reviewer"],"applies_to":{"box":[1000,910,1046,1008]},"text":"The two pits across the big chamber are holes about 7 yalm deep, not water, though the brief lists them as water. The decor draws nothing there: compose fills them from the floorplan's data-pit mark (W-11, W-12)."},
{"id":"pools-drawn","for":["reviewer"],"applies_to":{"box":[660,890,1410,1200]},"text":"The 23 small pools are filled inside the floorplan's outlines, as the brief and the cartographer ask. They now have the greener pond colour rm-f-pond (S-03), being small, still pools inside the floor. The game map shows only the one at the south end. If the pools on the zone's other maps have the water colour, one of the two has to change (Z-01); this folder does not show them."},
{"id":"south-pools-filled","for":["reviewer"],"applies_to":{"box":[840,1144,952,1208]},"text":"water-pool-10, water-pool-12 and water-pool-14 follow the closed outlines from the cartographer's handoff south-pools (F002) and reach the chamber wall. They cover the narrow rock bank before the wall and the coral shelf in pool 12 on purpose."},
{"id":"no-labels","for":["reviewer"],"applies_to":{"box":[620,795,1175,962]},"text":"labels.json is empty on purpose: the game map prints no name but the zone title, and the brief lists no exits. The two open ways in the north are passages to maps 173/2 and 173/1 of this zone, and nothing on a map says where a passage leads (E-04)."}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator report, 173/4, run of 2026-12-27, round r0

- F001, fixed: the decor has no fill in the two pits. The old fills were already gone from the file when this round began. compose now fills the pits, and in the preview the fill meets the line all round.
- Water: all 23 pools have the pond colour of the style guide (S-03) in place of the lake and river colour.
- The three pools at the south end follow the cartographer's new outlines and reach the chamber wall (F002).
- The style block in decor.svg is the one of today's tokens.css.
- Labels: none. The game map prints only the zone title, there are no exits, and passages get no name (E-04).
- Left out: corals, sea plants and coral shelves. The game map does not draw them.

Unsure of:
- Pond or water colour: the pools on the other maps of the zone should match, and they cannot be seen from here.
- Whether so many small pools help, as the game map shows only the south one.
""")
