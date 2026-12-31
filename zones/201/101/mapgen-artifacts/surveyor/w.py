import json
b=["cartographer","reviewer"]
h=[
{"id":"wall-lines-sparse","for":b,"text":"The wall lines cover only part of the rim (20 lines, about 2260 px), and a few lie on rocks away from the ground. The settings tried (tracers, waist, cliff drop, cliff run, reach, shortest line, deepest line) added none. The ground ends at a cliff in open air all the way round: take the missing rim from the edge in the texture and height maps. It is natural rock everywhere.","applies_to":{"box":[130,70,395,430]}},
{"id":"crater","for":b,"text":"A round hollow (about 21 to 24 yalms) inside a rocky ring (up to 30). It joins the walked ground in the pictures, but the walkable data leaves it out, so nobody seems to get there. The target of the trim does not count it.","applies_to":{"box":[304,76,392,160]}},
{"id":"rock-ring-removed","for":["reviewer","cartographer","decorator"],"text":"Removed by the trim: two ring-shaped groups of rock (0:91 and 0:92, syo_bos_iwa) that hover at 28 to 54 yalms over the crater. They hide its ground. There is no game map to say whether they are drawn.","applies_to":{"box":[312,88,379,153]}},
{"id":"high-rocks-removed","for":["reviewer"],"text":"The cut at 40 yalms takes the floating rocks above that height, over the way at G-7 and F-6 and over the crater. Some rocks beside the ground are cut through at 40 and look hollow or sliced in the pictures: that is the cut, not their shape."},
{"id":"floating-rocks","for":["cartographer","decorator","reviewer"],"text":"All loose rocks round the ground float in the air, from far below it to 40 yalms where the cut ends. None is part of the walked ground. They stay in the trim because they hide no floor."},
{"id":"sheet-at-zero","for":b,"text":"The data has a wide flat floor at height 0 under the whole map. Nothing is drawn there in the pictures (open air), and nobody reaches it. The cover lists its parts as floor no picture shows; it is no cave and no water I could see."},
{"id":"out-of-reach-doubt","for":b,"text":"brief.md calls the way and the northern ground (1540 square yalms) out of reach, starting from an exit in the south that was set by hand. The ground is unbroken between the two: 5.0 to 5.3 yalms at ten points checked from (235,322) to (280,360), no wall in the pictures. The cover counts it as reached. Not settled: an unseen wall, or two separate fights on one map, would explain it. An editor or the reviewer should decide whether F-03 (paler lines) applies.","applies_to":{"box":[134,89,371,341]}},
{"id":"h5-barrier","for":["cartographer"],"text":"The barrier at H-5 runs along the inner foot of low humps on the west rim. The 3D view shows uneven ground there and no built wall. The strip of floor behind it is very narrow.","applies_to":{"box":[241,144,256,185]}}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Cloister of Gales, 201/101: surveyor, r0

## Trim
One trim, `arena`: all the walked floor is on one level, and none of it lies over other walked floor.

- `cut` at height 40: rocks floating high up hid the way at G-7 and F-6 and part of the ground at J-4.
- `drop` 0:91 and 0:92: a ring of rocks hovering at 28 to 54 yalms over the crater at J-4. The cut alone would have left it sliced.

Cover: passes, 100% of the target visible (98.9% with nothing removed).

## Remarks and findings
None this round. The map has no game map, so nothing could be compared with one.

## Unsure
- **Is the north reached?** The brief says the way and the northern ground are out of reach; the cover counts them as reached. I found no break in the ground, but could not rule out an unseen wall.
- **The ring of rocks** may be wanted as a landmark. It is removed because it hides ground, though nobody seems to reach that ground.
- **Wall lines** are sparse, and no setting I tried added any. The rim has to be drawn from the pictures.
- **Floor at height 0** under the whole map is in the data only; I left it out of the target and did not mark it.
""")
