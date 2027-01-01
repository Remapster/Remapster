import json
json.dump([
 {"id":"F001","reply":"fixed","text":"Both sides of the covered way now end at the hall wall's two ends, in the west 315,919 and 295,909, in the east 1733,919 and 1753,909. The paper floor ends on the line between them, where the hall's floor already had its edge. The other side (wall-t3ebaa.1, wall-177) ended 3 px beside its wall end, so it moved too. 295,909 instead of 296,908 because the hall's wall ends there.","changed":["wall-86","floor-77","wall-t3ebaa.1","wall-178","floor-169","wall-177"]},
 {"id":"F003","reply":"fixed","text":"Added the south edge at y 1452, from 256 to 84 and from 1792 to 1960, pale like the rest (rm-s-wall_built, data-unreached). Both start on the corner of the rim. compose thins their outer ends, where the game map's line fades too.","changed":["wall-333","wall-334"]},
], open("out/replies.json","w"), indent=1)
h=json.load(open("out/handoff.json"))
h+=[
 {"id":"south-edge-ends","for":["decorator","reviewer"],"text":"The south edge of the land at y 1452 ends free at x 84 and x 1960 on purpose: the game map's line fades out there.","applies_to":{"box":[80,1446,1964,1458]}},
 {"id":"hall-shadows","for":["reviewer"],"text":"For F004: in my preview of this round a soft dark patch still lies on the walk at about 295,1070, and one at about 98,1230. At 148,1060 I see next to nothing. I looked closely at the outer hall west only. Nothing in the drawing was changed for it.","applies_to":{"box":[60,1040,340,1260]}},
]
json.dump(h,open("out/handoff.json","w"),indent=2)
r=open("out/report.md").read()
r=r.replace("There were no remarks and no findings.","""This run is for the ticket of 2026-12-31. Only the spots it names changed; the rest is the drawing of 2026-12-28.

## Remarks and findings

- **ticket-2026-12-31**: its F001 and F003 are done, see below. F002 is the decorator's, F004 is for compose.
- **F001**: the covered way at each round junction ends at the hall's mouth, sides and floor. The side across from the named one moved 3 px, to meet its wall.
- **F003**: the south edge of the land runs on at y 1452 to x 84 and x 1960, as a pale line.
- **F004**, only looked at: in my preview a dark patch still lies on the walk at about 295,1070, and one at about 98,1230. At 148,1060 there is next to nothing. I looked closely at the outer hall west only.""")
r=r.replace("## Unsure\n","## Unsure\n\n- `svgq.py finish` lists 37 drops with no line, the same as before this round; the tallest are 6.4 yalms, at 860,950 and 1188,950. I did not look into them, as no remark or finding names them.",1)
open("out/report.md","w").write(r)
