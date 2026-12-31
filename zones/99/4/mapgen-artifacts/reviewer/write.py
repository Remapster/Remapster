import json
d={"format":"remapster-review-delta/1",
"summary":"The map now has the arena with its corridors, checked on the new data, and its drops are shaded as on the original. The north way fades out, the name Trap Floor is gone and the two channels are water. One blemish is left: a pale strip of the lower corridor shows inside the new rock wall at the north end of the terrace.",
"remarks":{
"surveyor:arena-in-data":"followed: the upper trim shows the arena, the lower one the corridor under the north terrace and the way under the trap room to the foot of the shaft; the halls look as before",
"cartographer:north-way-fade":"followed: floor-2 has the four corners asked for and data-covered=\"no\"; both walls go on past y 576 and fade out, and the line of the drop at y 588 is still there",
"decorator:no-trap-floor-name":"followed: the label is gone; the room, the dashed corridor and the two fire stands stay"},
"coverage":{
"S1":"Channels are water by the brief's table of hollows (W-12), closed and filled; the pictures show dark dry ground, which does not count there. Arena shading is back. Two fire stands in place of the statue are right. Places 2, 3, 7 and 9: lamps, banners and small objects, nothing to draw; the side houses and the ring wall match the upper trim. Drops listed off the house lines are their overhang.",
"S2":"North way fades, the drop has its line and arrow, the terrace and ramps have their shadows. wall-12 is right: the 3D view shows two rock blocks with a wall between them on the terrace. Behind its middle part a pale strip of floor-19 shows: raised. Drops of 1.2 and 1.3 yalm beside the ramps at (950, 686) and (1035, 686) are 2 px long, on the slope of the drawn ramps: no line needed.",
"S3":"Places 5 and 6 are lamps hanging from the ceilings; both rooms and their corridors are as on the original, rightly.",
"S4":"The name Trap Floor is gone and nothing is left of it; trap room, dashed corridor and fire stands are clean.",
"S5":"Place 8 is a hanging lamp, nothing to draw. The passage to 99/3 has solid sides that fade out, as on the original and the game map.",
"whole":"Same ways, walls and rooms as the original; the differences are the rock blocks, the water in the channels and the fire stands, each with a reason. The game map shows only the halls, which match. No exits to other zones, so no exit arrows or names. Doors, labels and leaders: nothing but what the original has too. The islands reach lists are the arena, entered by the fall through the trap door: the reason holds. The terrace is high ground the walker does not reach, but the drawn ramp ways lead up to it, as on the original."},
"new":[{"role":"cartographer","cell":"H-5/b3","box":[986,656,998,663],"ids":["floor-19","floor-1"],"severity":"low","category":"design",
"title":"A pale strip of the lower corridor shows inside the rock wall on the terrace",
"text":"Between the ring wall and the middle part of wall-12, from (986, 656) to (998, 663), the floor of the corridor below shows as a pale patch without sides. The rock blocks to its left and right have bare paper inside, so the patch looks like a leftover. The 3D view shows solid rock wall there, and nobody gets onto it (F-05). floor-19 starts at y 656 and floor-1 ends at y 657, while floor-18 above them now leaves this part out. Right: bare paper there as in the two blocks. Let floor-19 start at y 663 and floor-1 end at y 656. wall-12, wall-9, wall-10 and the dashed sides wall-ta9850 and wall-4 south of y 672 stay as they are."}],
"changes":[
{"id":"F004","status":"fixed","why":"floor-2 now runs from y 544 to y 576 and joins floor-1. Both walls go on past y 576 and fade out, as on the original."},
{"id":"F005","status":"accepted","why":"E-09 of the style guide says that a line the arrow's light border crosses fades there (Spalose, 2026-12-29). The drop line is pale only right beside the arrow and still reads as a line across the way; the original looks the same."},
{"id":"F006","status":"fixed","why":"The label trap-floor is gone from the map; the room, the dashed corridor and the two fire stands are unchanged."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 (loop 4) of 99/4, Castle Oztroja [S]

The regeneration ticket is met: the arena is in this map's data in two trims, the drawing fits it, and its drops are shaded. All three remarks of 2026-12-30 are followed.

- Fixed: F004 (the north way fades out) and F006 (the name Trap Floor is gone).
- Accepted: F005. The style guide (E-09) lets a line fade where the arrow's border crosses it.
- New (`cartographer`, low): a pale strip of the lower corridor shows inside the new rock wall at the north end of the terrace, (986, 656) to (998, 663).

No finding is medium or worse.

## Routes

Walked near the five spots only, as this is an alternate.

- Passage to 99/3 (H-9) to the trap room (H-7), by H-9, H-8, H-7: clear. The four side rooms open off the cross halls.
- Trap room (H-7) to the arena (H-6): the dashed corridor under the room shows the way below. That people fall in through the trap door is not said on the map; R-07 wants plain floor and no name there.
- Arena (H-6) to the passage to 99/2 (H-4), by H-5: the corridor runs dashed under the terrace, then open to the drop with its red arrow, then fades. Raised the pale strip where it passes under the rock wall.
- Arena platform (H-6) to the terrace (H-5), by the bridges and the ring in G-6 and H-6: readable, as on the original.

## What I am unsure of

- **Water in the channels.** The floor data says deep water, the pictures show dark, dry ground. I followed W-12. The original still has the same channels without water, so the two maps now differ; an editor may want to look at 151/4.
- **The rock blocks (wall-12).** They stand in this zone's 3D view. I cannot see from this folder whether the present-day zone has them too and the original only leaves them out.
- **Two fire stands on the terrace**, about (987, 669) and (997, 669), are in the 3D view but not drawn. The brief does not list them as new and the original has none, so I raised nothing.
- **The arrow at the north drop** touches both corridor walls, where E-09 asks for about 2 px free. The original has the same arrow, so I raised nothing.
- **The way into the arena**, the fall through the trap door, comes from the data and was not tried in the game.
""")
