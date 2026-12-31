import json
p='out/labels.json'; d=json.load(open(p)); l=d['labels'][0]
l['anchor']['map']=[992,861]; l['arrow']['gap']=72; l['label']['offset']=[-172,0]
l['note']+="; moved 9 px south to the middle of the way's open end and off the grid line, and 20 px east so that the arrow starts at that end (E-05, N-05)"
json.dump(d,open(p,'w'),indent=2)
h=[
{"id":"arena-disc-open","for":["reviewer"],"text":"The round slab in the arena (arena-disc) is an outline without a fill on purpose: the data counts it as floor, about 0.3 yalm over the rock. The paper colour of L-01 would make it read as a place people cannot walk on. Whether it is stone or liquid is not known, so it is not drawn as water.","applies_to":{"feature":"arena-disc"}},
{"id":"posts-left-out","for":["reviewer"],"text":"The painted posts, ropes and banners along both walls, the gate frame at the east end and the four tripod stands round the slab are left out on purpose. There is no game map that draws them, and T-06 wants nothing added round an arena. An editor may want the posts or the gate frame; no stencil fits them. The gate frame stands against the rock and is no exit.","applies_to":{"box":[1184,768,1656,992]}},
{"id":"west-left-out","for":["reviewer"],"text":"Still open, from the cartographer: the bend, the south-west cavern and the side tunnel behind the exit are not drawn (E-02). If an editor wants them pale (F-03), the exit's name and arrow, which now stand on that ground, must move.","applies_to":{"box":[384,784,928,1312]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator's report, 139/102 Horlais Peak, r0

There were no remarks and no findings. This map has no game map, so shapes come from the texture map and the 3D views.

## Drawn
- The round dark slab in the arena (L-7), as an outline with its middle at 1552,892 and a radius of 56 px. It has no fill, because the data counts it as floor.
- The exit name Yughott Grotto. The arrow now starts at the open end of the way, and the name is clear of the grid line.

## Left out
- Water: the brief lists none. Stairs: the texture shows none on the drawn floor. One-way arrows: the data has no drops here.
- The painted posts, ropes, banners, gate frame and tripod stands: no game map draws them (T-06).
- Other names: no source here gives any.

## Unsure
- Whether the slab is stone or liquid.
- Whether an editor wants the posts and the gate frame shown. They are the most striking things in the hall.
- Whether the cave west of the exit stays out. If it is drawn pale, the exit's name must move.
""")
