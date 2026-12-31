import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='east-passage']
h+=[{"id":"lift-shaft","for":["decorator","reviewer"],"text":"The brown square at J-6 to K-8 is an open lift shaft that nobody can walk on, drawn as a pit for the remark lift-shaft-pit. The east corridor from the hall at I-7 ends at its west edge, with a line across. This replaces the earlier handoff east-passage and goes before F002 and the brief's passage to 275/0 at (1296, 896). Put no lift, platform, name or arrow there.","applies_to":{"box":[1287,811,1457,981]}},
{"id":"hall-piers","for":["decorator","reviewer"],"text":"The two shallow points in the west and east walls of the hall at I-9, tips (1046, 1120) and (1186, 1120), are solid piers, drawn for the remark wall-blocks-in-halls. The game map leaves them out.","applies_to":{"box":[1031,1067,1201,1173]}}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Cartographer's report, 275/13, r0 of the regeneration run

Only the two new remarks were drawn. There are no open findings, and the rest of the drawing is as it was.

## Remarks
- **lift-shaft-pit**: done. The shaft is one closed square, x 1297 to 1447 and y 821 to 971, marked as a pit; the preview fills it brown. Its west edge closes the east corridor. floor-3 is gone, and the handoff `lift-shaft` replaces `east-passage`.
- **wall-blocks-in-halls**: done. The west and east walls of the hall at I-9 each have one point, 32 px wide at the wall and 13 px deep, with tips at (1046, 1120) and (1186, 1120). The floor follows them. No doorway changed.

## Checks
- Lint, reach and doors are OK.
- The drops check is not OK: it lists 8 short drops of 1.5 to 1.7 yalm with no line, four in each hall, and 2 more at door frames with a line just off. None is new ground of this round; I left them without lines as small ornaments, as in the last run.

## Moved or left out on purpose, from the last run
- Corridor walls stand at the floor's edge, 18 px apart, not on the ribs 3 px further in.
- The four chambers have one shape.
- Small door frames, plinths, wall ornaments and the red floor pattern have no lines.
- The dividing wall and the stepped sides of the hall at I-9 differ from the game map and follow the data.
- The way past the east door _7mu is marked as not covered, so that its sides are solid.

## Unsure
- The pit goes against F002 (settled as fixed: corridor open) and against the brief, which still lists a passage to 275/0 at (1296, 896). The remark, tried in the game, goes before both.
- This folder's pictures show nothing past x 1297, so the shaft's size and place are the remark's, not measured here.
- The height map shows the piers' tips where the remark has them (about x 1045 and 1186). Their width at the wall is the remark's.
- Doors _7mt and _7mv seem to open straight into halls of 275/10. The short way past each is drawn at the door's width.
""")
