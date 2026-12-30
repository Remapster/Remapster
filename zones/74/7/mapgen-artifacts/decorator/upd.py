import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='hall-drop-one-way':
        e['text']=("The south part of the great hall lies 4.5 to 5 yalms below the north part, and nobody gets down there or up again: tried in the game client on 2026-12-29 (remark no-drop-arrows). So the ledge line at y 1052 is closed but for the ramp to the machine's ring, and has no red arrow, on purpose. The south part is not reached: the cartographer gives it no floor and pale outlines, and the decor puts nothing on it. The ramp and the ring are reached and stay floor.")
h.append({"id":"pale-line-ends","for":["cartographer","reviewer"],
 "text":"Small dark spots show where the pale outlines of the south part meet another line: at (962, 1088) and (1086, 1088), where wall-1 meets wall-tc656e and wall-t0442f, and just below the ledge at (971, 1054) and (1077, 1054). It looks as if the see-through ends lie over each other. They show only at high zoom; I changed nothing, as the lines are not mine.",
 "applies_to":{"box":[958,1050,1090,1092]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator's report, map 74/7, round r0 of the run of 2026-12-29, south part not reached

## Remarks
- no-drop-arrows: done. The arrows drop-west and drop-east were already out of decor.svg from the last run, and the preview shows none. The ledge line at y 1052 stays closed. The handoff hall-drop-one-way is corrected: nobody gets down, and the south part now has no floor and pale outlines.

## Changed in this round
- Only the handoff and this report. decor.svg and labels.json are as they were: none of the decor lies on the south part.

## Drawn, as before
- Stairs in the middle corridor: five lines.
- Five teleporter platforms, each a square with a circle in it; three of them have four corner posts (west and east chamber, east side of the great hall). The game map does not draw them.

## Left out
- Labels: the game map prints only the zone's title, and the data has no names or exits.
- Water: none in the data.
- Fallen columns, posts, the floor's grilles and the hanging parts of the machine: small, and the game map has none.

## Unsure
- Small dark spots where the pale outlines of the south part meet other lines, seen at high zoom (handoff pale-line-ends). They are in the walls, not in the decor.
- The platforms are an addition to the game map. They follow 74/5, as F001 asked; I cannot see that map from here.
""")
