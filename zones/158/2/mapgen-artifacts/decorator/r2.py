import json
json.dump([{"id":"F006","reply":"refused","changed":[],"text":
"These are steps, not a smooth ramp, so by F-08 the lines stay. 3D, looking uphill from low down, shows level treads with upright faces between them: `mg view 158/2 --at 795,1205 --yaw 20 --pitch -3 --height 157.6 --fov 70` (south-west, clearest), `--at 1185,835 --yaw 20 --pitch -8 --level L0` (north-east, the treads end at the inner rim), `--at 1176,1222 --yaw 160 --pitch -5 --height 161.6 --fov 70` (south-east). Looking downhill or from above the faces are hidden and the same ground looks smooth, for instance `--at 1216,1250 --yaw 270 --pitch -10 --height 166 --fov 70`. The height maps agree: sampled every quarter degree at 48 px from the middle of each flight, the height is level for 3.5 to 7 degrees, then jumps by about 0.25 yalm, some 16 times in a quarter turn; a smooth ramp would not have these level parts. That the game map draws no steps does not decide it: F-08 has them found in the texture and the height map. On 158/6 I cannot judge from here; if its turn has the same steps, the lines are missing there. If the zone is to have no step lines all the same, for one look on all its maps, say so and I take them out."}],
 open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='stairs-treads':
        e['for']=['reviewer','cartographer']
        e['text']="The ways up in three chambers have real steps, about 0.25 yalm high and 3.5 to 7 degrees wide, some 16 in a quarter turn. They show in 3D when looking uphill from low down, and in the height maps; from above or downhill they look smooth. The note ramps in the brief says otherwise; see the answer to F006. The floor under them stays plain in the floorplan, so nothing changes there. One line every 7.5 degrees is 5 px apart in the middle of the flight."
h.append({"id":"ledge-1-end","for":["reviewer"],"text":"With the walls built again, the free end of ledge-1 at (1197, 832) is square in the preview, as in F002. The end is compose's; the decor there is the same as when it tapered.","applies_to":{"box":[1190,822,1204,840]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','a').write("""
# r2

The floor and walls are built again (F005); their lines kept their place. The decor and the label are unchanged and clear in the new preview.

- **F006** (step lines on smooth ramps): refused. The 3D view from low down, looking uphill, shows treads and upright faces on all three flights, and the height maps show level stretches with jumps of about 0.25 yalm between them. The answer names the views, so that they can be repeated.
- **For the zone**: 158/6 is said to leave its turn plain. If that turn has the same steps, the lines are missing there. If the editors or the reviewer want no step lines in this zone, they can come out here.
- **ledge-1**: its free end is square again now that it is a built wall (F002).
""")
