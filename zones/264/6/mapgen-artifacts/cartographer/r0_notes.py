import json
h=json.load(open('out/handoff.json'))
e=[x for x in h if x['id']=='fallen-log'][0]
e['text']=("The two lines that end in the open are the sides of a hollow fallen log people walk through, from north-west to south-east. "
"wall-3, the east side, moved about 4 px west for F001 and is now (960,1022) (961,1034) (964,1040) (970,1050), along the inner foot of the wood. "
"log-east and log-east-fill use it as their inner side and must move with it. In the texture map the outer edge of that wood is at about x 966 on y 1036, 969.5 on y 1040, 971 on y 1044 and 974 on y 1048. "
"Keep the way between wall-2 and wall-3 clear.")
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","changed":["wall-3"],"text":
"wall-3 moved about 4 px west between y 1036 and 1048: x 962, 964, 966.4 and 968.8 on y 1036, 1040, 1044 and 1048 (before: 966, 968, 970.5, 973). It still starts on the bank at (960, 1022). "
"I measured the inner foot of the east side again, in the height map and the brightened texture map: about x 961.5, 964.5, 967 and 969 on those rows, 1 to 2.5 px east of the finding's numbers. So I took the small end of the 4 to 6 px. "
"The two lines are about 10 to 11 px apart from west to east, not 6: wall-2 runs along the middle of the west side's wood, and I left it, as the finding calls it about right. log-east and log-east-fill are the decorator's; the new points are in the handoff."}],
open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a="There were no remarks and no findings.\n"; assert a in r
r=r.replace(a,"""This run was for a regeneration ticket. One line changed, wall-3; the rest of the drawing is as it was.

## Remark and finding
- ticket-2026-12-31 and F001 (H-8): done. The east side of the fallen log, wall-3, stands about 4 px further west, along the inner foot of the wood, still joined to the bank at its north end. The way between the two sides stays open.
- The decorator's log-east and log-east-fill must follow; the new points are in the handoff.
""").replace("## What I drew","## What the drawing holds, from the first run")
u="## Unsure\n"; assert u in r
r=r.replace(u,u+"""- The log's inner foot, measured again, lies 1 to 2.5 px further east than F001 says, so wall-3 moved by 4 px and not by 6. The lines are about 10 to 11 px apart, where F001 speaks of a way of about 6 px.
- `svgq.py finish` names three doors, _pe2, _7b5 and _pe4. None is near wall-3, and I did not look into them in this run.
""")
open('out/report.md','w').write(r)
