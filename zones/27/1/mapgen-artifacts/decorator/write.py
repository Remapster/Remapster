import json
p='out/handoff.json'; h=json.load(open(p))
i=[k for k,e in enumerate(h) if e['id']=='rope-ladder-sign']; assert len(i)==1
h[i[0]]={"applies_to":{"box":[760,760,786,786]},"for":["editor","reviewer"],"id":"climb-round-hall",
"text":"The climb between the north-west tunnel and the round hall has the red two-way arrow across ledge-1 now (E-09), as F003 and ticket-2026-12-31 ask, and no picture of the ladder. This takes back the older handoff rope-ladder-sign. Not settled: whether people can climb up there. The 3D view shows a ladder from the hall floor to just over the edge of the tunnel, 6 yalm up, and nothing that speaks for down only. The data has just the drop, with no way back, and knows no ladders. Editor: please check it in the game. If people can only go down, it is rm-one-way, pointing south-east. The arrow has 0.3 of its size, the smallest L-06 allows, as the doorway is only some 11 px wide; the wings of its heads come closer than 2 px to the ends of the door jambs."}
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
json.dump([{"id":"F003","reply":"fixed","text":"rope-ladder is gone; climb-round-hall, a rm-two-way at 0.3 of its size, lies across the middle of ledge-1 with one head in the tunnel and one in the hall. I looked at the ladder in the 3D view again: it reaches from the hall floor to just over the tunnel's edge, so I kept to two-way. That people can climb it is still not proven by the data; the handoff climb-round-hall asks the editor.","changed":["rope-ladder","climb-round-hall"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Phomiuna Aqueducts, map 27/1: decorator, round r0

This round is for the remark ticket-2026-12-31 and the finding F003, which ask for the same thing.

## Changed
- **Climb at the round hall** (F-6): the small picture of a ladder is gone. A small red two-way arrow lies across the ledge in its place, one head in the tunnel and one in the hall. It has 0.3 of its full size, the smallest the style guide allows, because the doorway is only some 11 px wide.

## Kept
- Everything else: the water in the channel and the small hall, the steps at both ends of the channel, and Tavnazian Safehold with its arrow.

## Unsure
- Whether people can climb up at the ladder. The 3D view shows it from the hall floor to just over the edge of the tunnel, which speaks for both ways. The data has only the drop, with no way back, and knows no ladders. A look in the game would settle it; if people can only go down, the arrow becomes a one-way arrow pointing south-east.
- The heads of the arrow come closer than 2 px to the ends of the door jambs. They touch no wall, and a smaller arrow is not allowed.
- 27/2 was not in this folder, so the arrow was not compared with the climbs there.
''')
