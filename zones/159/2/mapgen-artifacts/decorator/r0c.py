import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='garden-pond-drawn':
        e['applies_to']['box']=[832,968,932,1080]
        e['text']="The pond is in the data (-2 yalm, lily pads) though the game map shows plain ground. It now fills all between the outer wall wall-t61e1f and the island's shore (the edge of floor-16), after the cartographer's garden-pond-floor. The thin shore line runs only round the island; along the bank ledge-24 and ledge-25 are the edge."
h=[e for e in h if e['id'] not in('one-way-to-map-1','arrival-only-e10')]
h+=[{"id":"one-way-to-map-1","for":["reviewer"],"applies_to":{"box":[1340,1388,1400,1428]},"text":"The red arrow at the end of the way to 159/1 is what arrow-to-map-1 asks for (E-09). No ledge is drawn at it on purpose: the edge lies past the end of this map, on 159/1. Its tip reaches about 8 px past the fading end."},
{"id":"arrival-only-e10","for":["reviewer"],"applies_to":{"box":[600,1290,930,1440]},"text":"The data marks exit z4fe as one where people only arrive. By E-09 it has no brown exit arrow, and a red one-way arrow points into the map. arrow-to-map-1 does not ask for this; the three older red arrows are as they were. The name stays, nearer to the cave. To undo it: take out one-way-arrival and give exit.zone_line:z4fe back its arrow (angle 35, gap 63, length 84) and offset (140.88, 93.12)."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator's report, map 159/2, round r0

A regeneration ticket for the new part of E-09: a one-way drop to another map has the red arrow on the map people leave from too.

**Remark**
- arrow-to-map-1: done. A red one-way arrow (`one-way-to-map-1`, size 0.7, about 35 px long) at (1360, 1408), pointing right. No ledge, stairs or name there. The three older red arrows are unchanged.

**Also changed**
- Garden pond: follows the cartographer's new wall and shore. The shore line runs only round the island, as the bank has its own ledges.
- Den of Rancor at E-10: the data marks that people only arrive here. By E-09 the brown exit arrow is gone and a small red arrow (`one-way-arrival`, size 0.6) points into the map. The name moved nearer to the cave. No remark asked for this.

Everything else is as in the last run.

**Unsure**
- E-10 rests on the data's mark alone; it was not tried in the game. The handoff arrival-only-e10 says how to undo it.
- The tip of the arrow at K-11 reaches about 8 px past the fading end of the way.
- The upper western passage to map 159/4 has no mark of its own; it lies over the lower corridor.
- The two eastern caves have the same name twice, close together, as a label holds one arrow only (F007).
- The altar is left out, as the one-way arrow covers it.
- The thick roots in the garden are not drawn as trees.
""")
