import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Hall, stage and corridor are now natural floor and uneven walls, which fits the rough stone in 3D. Ways, walls, stairs and names are clean. The side devices are the same model as on 14/1, but whether they are drawn alike is unchecked: the drawing of 14/1 is not in the sandbox."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed: all floors and walls are natural, and 3D shows the same rough stone in hall, stage and corridor. The outline of the side devices fits this map's data; it could not be compared with the drawing of 14/1, see the new finding for data",
"decorator:ticket-2026-12-31":"open in one point: the plates are unchanged, as the drawing of 14/1 is in no sandbox. In 3D the west device and its counterpart on 14/1 are the same model; see the new finding for data"}
d["new"]=[{"role":"data","cell":"H-9/a3","box":[936,1110,1112,1170],"ids":["plate-west","plate-east","wall-t89c92","wall-tbe842","wall-1","wall-2","wall-3","wall-4"],
"severity":"low","category":"design","title":"Side devices not yet compared with their drawing on 14/1",
"text":"ticket-2026-12-31 wants the two side devices beside the stairs drawn as on 14/1 (Z-01). Nobody in this run could check it: the finished map of 14/1 is in no role's sandbox. In 3D the west device here and its counterpart on 14/1 are the same model: rock back, two arms, round dark plate with the same pattern, same steps in front. Here each is a closed rock back with bare paper, two tapering arms and a plain brown circle of radius 12 px without fill. Please hold this beside 14/1. If that map draws them so, nothing is to do; if not, give the cartographer (back and arms) and the decorator (plates) the shapes of 14/1. No fault is seen on this map itself. Also in: I-9."}]
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of map 14/3, Hall of Transference (regeneration ticket)

All 19 cells looked at. One new finding, low, for the editors (`data`): the side devices still have to be compared with the drawing of 14/1. Nothing goes back to a role.

## The ticket

- Natural hall and corridor: done, and right. Every floor is natural ground and every wall natural. In 3D the hall, stage, stair parapets and corridor have the same rough, mottled stone without joints.
- Side devices as on 14/1: not settled. I found the 14/1 hall in 3D (`mg view --of 1`) and its counterpart of the west device is the same model. The finished map of 14/1 is not in the sandbox, so I could not compare the two drawings.

## Routes

- South platform to Promyvion - Mea: H-11, H-10, H-9, H-8, H-7, H-6, H-5, H-4. Down the short steps, through the hall, up the wide stairs, through door _0e2, along the corridor to the arrow. Open and clear all the way.
- Promyvion - Mea to Tahrongi Canyon: the same way back. The stage reads as closed to the hall, the stairs as the way down. The name stands once, with one leader (F001 stays fixed).
- Round the hall: G-9, G-10, G-11, G-12, H-12, I-12, I-11, I-10, I-9. The wall is closed all round; pillars and columns read as solid.
- Side recesses: G-8 and I-8. Closed by a ledge to the hall, no way up seen.

There is no game map to compare with.

## Cleared up

- lint: the two loose ends of ledge-tacde2 are the open foot of the platform's steps.
- doors: _0e2 has the clear width between its jambs; _0e7 and _0e8 lie on the rock backs of the side devices and are no doorways.
- drops, labels, leaders and decor-check are clean. stops.geojson has no lines.

## Unsure

- Whether 14/1 draws the side devices as this map does (see the finding).
- The grille door at y 608 in the corridor: whether it opens for players is not known (handoff corridor-door).
- Whether anybody gets into the side recesses. If not, their lines should be paler (F-03) or the ground bare paper (F-05).
''')
