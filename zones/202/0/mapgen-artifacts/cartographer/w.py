import json
t="Done as a shallow round bulge with its tip at (775, 400), on the foot of the rock in the height map. wall-1 and the edge of floor-1 run through the same points: 752,391, 764,397, 775,400, 787,397, 805,390."
json.dump([{"id":"F001","reply":"fixed","text":t,"changed":["wall-1","floor-1"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"north-wall-bulge","for":["reviewer"],"text":"The bulge in the north wall follows the foot of the rock in the height map (F001, ticket-2026-12-31). The walkable data stays clear of a larger wedge, down to about 778,428, but the ground there is a gentle slope, so it is drawn as floor.","applies_to":{"box":[750,385,820,430]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
s=open('out/report.md').read()
a,b=s.split("No feedback and no findings were open.\n\n**Drawn:**")
s=a+"""**This round:** one change, the rest is as the last run left it.
- ticket-2026-12-31 and F001: the pointed notch in F-3 is now a shallow round bulge with its tip at 775,400. Wall and floor edge moved alike. The height map agrees with the remark: the rock ends at about y 400 there.

The rest of this report is from the first drawing and still holds.

**Drawn:**"""+b
s=s.replace("**Unsure**\n","**Unsure**\n- At the bulge the walkable data keeps clear of a larger wedge, down to about 778,428. The height map shows a gentle slope there, so it is drawn as floor; it was not tried in the game.\n")
open('out/report.md','w').write(s)
