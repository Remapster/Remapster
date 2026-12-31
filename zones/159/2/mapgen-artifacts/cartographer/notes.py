import json
from pathlib import Path
p=Path('out/handoff.json'); h=json.loads(p.read_text())
i=next(k for k,e in enumerate(h) if e['id']=='garden-pond-floor')
h[i]={"id":"garden-pond-floor","for":["decorator","reviewer"],"applies_to":{"box":[832,968,932,1080]},
"text":"Redrawn after garden-pond-outline and F005. The pond (water at -2) now fills all between the outer wall wall-t61e1f and the shore of the island, which is the edge of floor-16. pond-garden and pond-garden-edge must follow. Water, along the wall: (916,979) (916,973) (871,973) (843,1000) (837,1010) (837,1037) (843,1048) (871,1075) (916,1075) (916,1069); then along the bank (916,1056) (920,1051) (920,1049); then the shore: straight at y 1049 to (880,1049), round end through (858,1024) to (880,999), straight at y 999 to (920,999); then the bank (920,997) (916,992) back to (916,979). The shore line runs only along the island, from (920,999) round to (920,1049): along the bank the ledges ledge-24 and ledge-25 are the edge. The game map shows plain ground here."}
h[i+1:i+1]=[
{"id":"garden-bank-ledge","for":["decorator","reviewer"],"applies_to":{"box":[912,975,944,1073]},
"text":"ledge-24 and ledge-25 are the edge of the garden's bank (about -0.2) over the pond and the island (-1.5), drawn as garden-bank-ledge asks. They end free at x 928 on purpose: from there people walk down the slopes between x 928 and 940. No red arrow here, as the slopes lead back up."},
{"id":"garden-middle-step","for":["editor","reviewer"],"applies_to":{"box":[936,1008,944,1040]},
"text":"Question: between the two garden slopes the height map has an upright step at x 940, from y 1010 to y 1038, up to 1.3 yalms high (-1.5 to -0.2). W-05 would give it a line; garden-bank-ledge says that all between y 998 and y 1050 stays without one, so none is drawn. Is that meant for this step too?"},
{"id":"one-way-to-map-1","for":["decorator","reviewer"],"applies_to":{"box":[1344,1393,1386,1423]},
"text":"The passage to 159/1 is a one-way drop (E-09, the reason of this run): the data marks that people only leave here. The 3D view of the zone shows stairs up from about x 1350, then a broken floor edge with rubble at about x 1430, about 2 yalms high by eye, down to the east. That edge lies past the end of this map, so no ledge is drawn here. This map needs the red one-way arrow at the end of the way, pointing east, at about (1364,1408), in the 26 px wide corridor. The two passages to 159/4 have no such mark in the data."}]
p.write_text(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
Path('out/replies.json').write_text(json.dumps([{"id":"F005","reply":"fixed","text":"The outer wall now runs at y 973 and y 1075 along the pond, with straight slanted sides to (843,1000) and (843,1048), and steps in to y 979 and y 1069 at x 916, as garden-pond-outline asks (the texture has that step at about x 921). The shore has straight sides at y 999 and y 1049 and one smooth round end at x 858; the bump at (886,996) is gone. The bank's edge has its ledges after garden-bank-ledge. The decorator's pond-garden and pond-garden-edge must follow; the handoff garden-pond-floor gives the points.","changed":["wall-t61e1f","floor-16","ledge-24","ledge-25"]}],indent=2)+'\n')
r=Path('out/report.md'); s=r.read_text()
u=s.index('## Drawn')
s='''# Map 159/2, round r0, cartographer

A run for a regeneration ticket. Only the garden (G-8) changed in the drawing; all else is as it was.

## Remarks and findings
- garden-pond-outline: done, with the points it gives. wall-t61e1f is the outer wall, floor-16 has the new shore.
- garden-bank-ledge: done. ledge-24 (north) and ledge-25 (south) end at x 928; the slope between them has no line.
- F005: fixed by the same change.
- New rule E-09: the passage to 159/1 (K-11) is a one-way drop. Its edge lies at about x 1430, past the end of this map, so nothing changes in the drawing. The red arrow is the decorator's; the handoff one-way-to-map-1 says where.

## Unsure in this run
- Between the two garden slopes the ground has an upright step at x 940, y 1010 to 1038, up to 1.3 yalms high. W-05 would give it a line, but garden-bank-ledge asks for none there. Left out, and asked in the handoff garden-middle-step.
- The texture has the pond's outer wall step in at about x 921, the remark says x 916. Drawn at 916, where the bank ends.
- The height of the drop towards 159/1 is judged by eye from the 3D view.
- The remark says that 159/3 has the same ledge. That map is not in this folder, so it was not compared.

# From the first run (2026-12-27), still so

'''+s[u:]
r.write_text(s)
