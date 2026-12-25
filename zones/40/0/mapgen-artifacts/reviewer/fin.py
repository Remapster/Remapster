import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well and follows its original. The three ways the editors asked to close, at D-7, F-6 and I-9, are now closed where their walkable ground ends, with no fade and no exit label. The gap beside the tunnel mouth at F-6 is closed, and nothing new was found."
d['remarks']={"cartographer:gone-exit-d7":"followed","cartographer:gone-exit-f6":"followed","cartographer:gone-exit-i9":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"wall-2 now runs on to (762,735), the end of wall-17, with the floor's edge along it; the mouth between wall-17 and wall-16 is still open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 40/0, Dynamis - Buburimu (second loop)

No new finding. F001 is fixed, and the three new remarks are followed. Nothing sends the map back.

## The remarks

- **gone-exit-d7**: the way is floor with walls and closed at x 448, where the walkable ground ends.
- **gone-exit-f6**: the tunnel is closed by a dashed line at y 672, where its ground ends. Its mouth in the south-east stays open.
- **gone-exit-i9**: the way is floor with walls and closed at y 1216, where the walkable ground ends.

## What I am unsure of

- **The fence at the south gate (I-9, about (1151, 1105)).** A low fence stands across the way there. The walkable data runs on under it and the table of differences does not list it, so I took the end of the ground as the place where the player stops. The data here does not show whether the fence stops a player in the event. If it does, the way has to be closed there instead, some 110 px further north. An editor who knows the zone can settle it.
- **The dashed line across a blind end (F-6, K-6).** E-08 has a rule for open mouths only, none for a closed end. I let the line stand, as it shows that the way ends under rock.
- **The five place names** are the original's; this zone's game map prints none. I judged them by T-03.

## What the tools flag and I let stand

- reach: 26 islands. They are the main land itself (there is no exit to start from), spits and islets nobody reaches, and the insides of small rocks and of the outpost.
- lint: 29 loose ends: short ledges and stone walls, and the open ways to the beaches.
- leaders: Outpost's leader crosses its own building and one wall, which N-11 allows.
- drops: 966 beside walked floor have no line, and 114 more have one just off. I read only the tallest in the list and did not crop them one by one. The original is approved, and I looked closely only at the listed places where the drawing changed.
- decor-check: rocks and the lighthouse lie on their own outlines; one rock touches the road's edge.
""")
