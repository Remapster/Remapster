import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='bridge-pits':
        e['text']="The shaft on both sides of Breakaway Bridge is two pits (W-12), wall-41 and wall-42; compose fills them brown. Put nothing on the brown but the stairs' own treads. Both outlines are built lines on purpose, also along the rock: one closed outline can have only one class, and a natural one makes the bridge's edges swell (F007, ticket-2026-12-31). Along the planks they lie exactly on wall-33 and wall-34. Along the rock their bends are drawn as curves, with points on tenths of a px, so that they still read as rock."
    if e['id']=='fishing-water':
        e['text']+=" The bank lines are unchanged in the run of 2026-12-31. F008 is about the fill of this water and is the decorator's: the brief lists all three parts as hollows with water."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"The bridge's edge is one straight built line of 3 px on both sides, with the brown up to it. I tried your way first, the pit's line 1 px inside: it showed on the planks by up to about 1.5 px, and on the same x it still did a little. So wall-41 and wall-42 are built lines now and lie exactly on wall-33 and wall-34. So that the rock side does not get hard corners, its bends are curves, and the edges of floor-7, floor-23 and floor-30 follow them. wall-t76238 and wall-t812a6 now start where the ramp's and the stairs' ends meet the ring, as the piece before that doubled the pit's line. What it costs: along the rock the pit's line is an even 3 px and no longer varies in width as a natural line does. The dark specks of about 2 px at (1052, 1090) and (1160, 1142) are still there (F004, compose).","changed":["wall-41","wall-42","wall-t76238","wall-t812a6","floor-7","floor-23","floor-30"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
new='''# Report: 26/2 Tavnazian Safehold, second run of 2026-12-31, r0

## This round
- ticket-2026-12-31, H-9 (F007): each edge of the plank bridge is now one straight built line of 3 px, with the brown up to it. The outlines of the two pits, wall-41 and wall-42, are built lines and lie exactly on the bridge's edges.
- The rock side of the pits keeps its shape. Its bends are curves, up to about 3 px inside the old corners, and the floor's edges follow them.
- ticket-2026-12-31, G-9 and F-9 (F008): the fill of the water is the decorator's. Nothing is changed in the drawing there.

## Unsure of in this round
- The pit's line along the rock is an even 3 px now, where W-01 wants a natural line beside rock. One outline can have only one class, so the bridge's straight edge went first, as the ticket asks.
- The dark specks of about 2 px where the end of each way meets the ring are still there. They come from compose (F004).
- Pit or hole is still open: the question to the editor stays in the handoff (bridge-pit-or-hole).

# Earlier run (2026-12-31, F005)

'''
r=r.replace('# Report: 26/2 Tavnazian Safehold, run of 2026-12-31, r0\n\n## This round','## What I did in that run',1).replace('## Unsure of in this round','## Unsure of in that run',1).replace('- Beside the bridge the edge is up to about 1.5 px thicker than other walls, as the pit\'s line lies against the planks\' line.\n','- Beside the bridge the edge was up to about 1.5 px thicker than other walls. Put right in the run above.\n')
open('out/report.md','w').write(new+r)
