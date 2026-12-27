import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='wall-holes':
        e['text']=("Five dark holes high in the wall of the spring cave, 3 yalms and more over its floor, are marked as no floor. "
          "Draw the cave wall closed across them. They are openings in the wall, not holes in the ground: no data-hole there.")
h=[e for e in h if e['id']!='west-pits-rims']
h.append({"id":"west-pits-rims","for":["cartographer","decorator","reviewer"],
 "applies_to":{"box":[40,288,53,316]},
 "text":"The only two pits of this map (style guide W-11) lie west of x 64, outside this map's own data, so the trim and its height picture do not show them. "
 "Rims read by eye from `mg extract view 173/1 --trim tunnel --of zone --box 35 280 70 318`, in px. "
 "North pit: (162, 1168), (162, 1178), (170, 1198), (182, 1207), (192, 1208), (198, 1203), (196, 1190), (197, 1180), (196, 1170), (192, 1163); its north side, about y 1163, runs in under the cavern wall. "
 "South pit: (179, 1228), (185, 1224), (198, 1224), (202, 1225), (209, 1235), (210, 1241), (206, 1253), (198, 1259), (187, 1259), (182, 1253), (181, 1247), (183, 1235); its south rim meets the bank of the cavern wall. "
 "About 4 map units of floor lie between them. The dark tube north of the north pit (y 1134 to 1162) and the black patch south of the south pit (from y 1264) are behind the wall: not part of the pits. "
 "Inside this map's data nothing is a pit: its lowest surface shown is the cavern floor at -1.9, the small white gaps are rock pillars, and the dark spots in the spring cave are pools."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'
t=open(p).read().rstrip()
t+="""

## Run of 2026-12-27 (#350, holes and pits)

- `trim.json` is unchanged. The cover was run again: 98.45%, passes; the wall lines were previewed and looked at.
- The ticket's pits are the two in the west hall, at x 40-53, y 290-315. They lie outside this map's own data, so no trim can show them. The new handoff `west-pits-rims` gives their rims, read by eye from the view of the whole zone.
- No pit was found inside this map's data. The handoff `wall-holes` now says that the holes in the spring cave's wall are no pits.
- No feedback and no open findings to answer.
- Unsure: the rims are good to about 2 px. The north rim of the north pit is partly under coral, so where it meets the wall is less sure.
"""
open(p,'w').write(t)
