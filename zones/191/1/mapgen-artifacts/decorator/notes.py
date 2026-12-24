import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='arrows-at-geysers']
for e in h:
    if e['id']=='geysers-not-drawn':
        e['text']="The brief has three geysers as markers, at (1299,431), (1207,1073) and (1077,1135). They are not drawn: the game map shows none, and markers are not part of the drawing. They do carry players up (remark geyser-ways)."
h.append({"id":"no-arrows-at-geysers","for":["reviewer","cartographer"],"text":"ledge-1 (J-3/c4), ledge-2 (H-9/d2) and ledge-3 (I-8/d4) have no one-way arrow on purpose: geysers carry players up there, so the ways go both up and down (remark geyser-ways). This replaces F004. Only ledge-4 (E-10/b3) and ledge-5 (F-12/d2) have one. Without an arrow, the three ledges are drawn like walls and can read as closed ways, at ledge-1 the whole way in from North Gustaberg. I know of no sign in the style guide for a drop that goes both ways, so I added none. The cartographer's handoffs that call all five ledges one way, down, are out of date for these three."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator's report, 191/1, r0

**Remark geyser-ways**: done. The red one-way arrows at ledge-1 (J-3/c4), ledge-2 (H-9/d2) and ledge-3 (I-8/d4) are gone, because the geysers there carry players up. The arrows at ledge-4 (E-10/b3) and ledge-5 (F-12/d2) stay as they were. There were no open findings, and nothing else changed.

The whole decor:

- **Water**: ten hot pools in the pond colour with a thin edge, in the holes of the floorplan.
- **Decorations**: the rock at the north-west side of each large pool, traced from the texture, and the two one-way arrows.
- **Stairs**: four flights in the covered ways, two in the north-west, one in the west, one in the south-west. Lines are 4 px apart, so there are fewer than the real steps.
- **Labels**: South Gustaberg where the game map prints it, North Gustaberg at its arrow. The game map names nothing else but the zone, in its title banner, and draws no landmarks.

Unsure:

- Without arrows, ledge-1, ledge-2 and ledge-3 look like walls across the way. At ledge-1 this makes the way in from North Gustaberg look closed. The style guide has no sign for a drop that goes both ways; the editors may want one, or the geysers drawn.
- The game map draws no pools. They are here because the floorplan leaves holes for them and they help people find their way.
- The small puddles, loose boulders and the rocks beside the small pools are left out, and so are the three geysers, which the brief lists as markers.
- The light border of the two arrows still pales the ledge and walls beside it (F003, for compose).
""")
