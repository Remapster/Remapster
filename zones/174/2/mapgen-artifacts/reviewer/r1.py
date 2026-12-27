import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="Both findings are fixed and nothing new turned up. The map shows every way, exit and passage of the tunnel open, with walls that follow the data and the game map; it can go to the editors."
d["changes"]=[
 {"id":"F001","status":"fixed","why":"wall-t44f28 goes round the west rock and the corner of wall-te38a1 reaches out along the east one; the gap of about 19 px is open with no line across, the floor's edge follows, and the passage south of it keeps its full width."},
 {"id":"F002","status":"fixed","why":"The wall and the floor's edge go round all three shoulders, at I-5, G-9 and H-12, and fit the height map; at I-5 and H-12 the bend is where the game map has it."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Report of the reviewer, 174/2, review r1

F001 (the doorway of _4u0) and F002 (three shoulders of rock) are fixed. All 34 cells of this review looked at; no new finding.

## What I am unsure of

- **The free-standing boulders on the sand.** Six stand free, near (592, 1220), (616, 1198), (824, 825), (1020, 1427), (1088, 1218) and (1116, 1197). The four that the brief measures take 34 to 45 square yalms and rise about 3 to 4 yalm. W-08 leaves out holes under 9 square yalms, so by size they could have an outline. The game map draws none and the brief says to draw none, so I raised no finding. An editor may want to decide it.
- **The small rock in the doorway of _4u0**, at (903, 1170). I take it for the door itself, because it stands in the middle of the door's box; the data does not say so. It is not drawn.
- **Height tones.** The floor is nearly one tone, though the low cave lies about 10 yalm under the main floor. One step of tone is 15 yalm here by mapgen's own minimum, so I raised nothing.

## The tools

- lint, reach, doors and labels found nothing. The doorway of _4u0 now counts as open.
- drops still lists the short rocky steps at the mouths of the ramps (handoff small-rock-steps), and one of 4.7 yalm past the zone line, which is not on the map's floor.
""")
