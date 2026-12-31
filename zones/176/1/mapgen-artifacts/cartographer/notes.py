import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('central-steps','east-steps')]
h+=[{"id":"central-steps","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[960,992,1046,1080]},
"text":"Remark central-steps-ledges: four rock steps of about 2 yalm, ledge-44 to ledge-47 from north to south, high side south. They are no stairs: take out the thin stair lines there. People get down northwards over ledge-44, ledge-46 and ledge-47 and not back up, so the red arrow points north. ledge-45 is walked both ways round its east end: its free end at (1016,1031) and the gap to the wall are meant, so keep the arrow off that gap. The wall beside it (wall-19, x 1007 to 1030) was moved out by up to 4 px to the edge of the rock, as compose closed the gap otherwise. The floor between the ledges is cut off from one side on purpose."},
{"id":"east-steps","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1390,904,1470,986]},
"text":"Remark east-steps-ledges: four rock steps of about 2 yalm, ledge-48 to ledge-51 from north to south, high side north, each from wall to wall. They are no stairs: take out the thin stair lines there. People get down southwards and never back up, so the red arrow points south. The floor between the ledges is cut off on purpose."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read().rstrip()
r+='''

# Regeneration run of 2026-12-31, round r0

- **central-steps-ledges**, done: four natural ledges in H-8 (`ledge-44` to `ledge-47`), at the points of the remark. The second from the north ends in a point at (1016,1031) with the gap beside it; the other three meet both walls.
- To keep that gap I moved the east wall beside it (`wall-19`, x 1007 to 1030) and the floor's edge out by up to 4 px, to the edge of the rock. It had been drawn inside the rock edge, under 6 px from the ledge's end, and compose joined the two.
- **east-steps-ledges**, done: four natural ledges in K-7 and K-8 (`ledge-48` to `ledge-51`), at the points of the remark, each from wall to wall.
- Two end points were moved by 1 to 2 px onto the wall: the west end of `ledge-44` and the east end of `ledge-46`. compose joins the others.
- The heights and the drops in `stops.geojson` agree with both remarks.
- `stops.geojson` also has drops of 1.7 to 1.8 yalm at (868,640) and (796,830). They are the inner edge of a narrow shelf along the cave wall, so they get no line (W-05).
- `svgq lint` names the free end of `ledge-45`; it is meant.
- Nothing else in the drawing changed. I checked the two tunnels closely and the rest only on the whole preview.

## Unsure
- The gap beside `ledge-45` is only about 5 px wide on the finished map. It shows close up, but is small at full view.
- This run's folder has no `walls.svg`, so nothing could be compared with the traced lines.
- The brief names the trims `caves` and `under-bridges`, but the pictures here are L0, L1 and L2. I used L0.
'''
open('out/report.md','w').write(r)
