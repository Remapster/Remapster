import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hall-ornament-drops': e['text']="The drops without a line that svgq finish lists are small posts of up to about 4 yalm in the two halls, and the ornament at the tips of the piers. Left out on purpose."
h+=[{"id":"hall-piers","for":["decorator","reviewer"],"text":"For wall-blocks-in-halls: the shallow points in the middle of the hall walls, four in the west hall and two in the middle hall (west and east), are solid piers and part of the wall line. The game map does not draw them. The corridor mouths are unchanged.","applies_to":{"box":[585,1001,1199,1103]}},
{"id":"door-13-short-lines","for":["decorator","reviewer"],"text":"For door-without-blots and F002: the short lines beside door _pmc are pieces of their own, wall-tbcfc7.1 and wall-t458d2.1. Joined to the chamber walls, compose slants the sides of the way beyond from the door's 12 px out to 18 px; apart, the sides run straight.","applies_to":{"box":[908,890,940,936]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The steps up to y 926 are gone. One short line stands on each side, (915, 929) to (918, 929) and (933, 929) to (930, 929), and the way beyond begins at that line, 18 px wide. The opening is 12 px between the line ends, about 9 px clear of ink, the same as at the door to 275/14. The short lines are pieces of their own, as compose otherwise slants the sides of the way beyond. Checked in the preview.","changed":["wall-tbcfc7","wall-tbcfc7.1","wall-t458d2","wall-t458d2.1","floor-2","floor-5"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 275/15, round r0 (regeneration ticket)

- **wall-blocks-in-halls, done.** Six piers are now part of the wall line, each 32 px wide at the wall, with the floor following. Tips: square hall (636, 1014), (636, 1090), (598, 1052), (674, 1052); long hall (1047, 1052), (1186, 1052). They are 13 px deep, the west one of the long hall 14 px, as its given tip asks. The doorways are unchanged.
- **door-without-blots and F002, done.** The steps up to y 926 are gone. One short line stands on each side of door `_pmc` at y 929. The opening is 12 px, and the way beyond starts at the line and is 18 px wide.
- The two short lines are pieces of their own (`wall-tbcfc7.1`, `wall-t458d2.1`). Joined to the chamber walls, they made compose slant the sides of the way beyond.
- **ticket-2026-12-31, done**: it names the two remarks above.
- Nothing else in the drawing changed. `svgq.py finish` still lists drops in the halls with no line: small posts and the ornament at the piers' tips, left out on purpose.

Unsure of:
- `barriers.geojson` shows the piers a little wider at the wall than 32 px, about 44 px with the ornament at their feet. I kept to the remark's 32 px.
- I cannot see the other maps of the zone from here, so whether the points match those in 275/8, 275/9, 275/11, 275/12 and 275/16 is for the reviewer to check.
''')
