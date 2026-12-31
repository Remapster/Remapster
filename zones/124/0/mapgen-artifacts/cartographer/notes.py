import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='short-tunnels':
        x['text']="The tunnel (984, 1008) to (1000, 1007) is very short, so each side shows only one to three dashes. The one from (950, 1073) goes on dashed over the bare paper to the clearing's new west wall at (976, 1068) and (978, 1074), and from there under the clearing's ground to the sunken way."
h.append({"id":"h8-sides","for":["decorator","reviewer"],"applies_to":{"box":[957,1034,1060,1104]},
"text":"The west and east walls of the H-8 clearing stand at the foot of the step now (h8-clearing-sides). The strips outside them, x 960 to 976 and x 1041 to 1056, are raised ground nobody gets onto: bare paper (F-05), though the texture map shows ground there. The west tunnel crosses the western strip with dashed sides: keep trees and other stencils off it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Yhoator Jungle, cartographer, r0 of the run of 2026-12-31

There were no findings. I worked on the one new remark and left the rest of the drawing as it was.

## Remarks
- **h8-clearing-sides**: done. The west and east walls of the H-8 clearing run along the points the remark gives, as natural walls, and the floor outside them is gone. The west wall meets the dashed sides of the west tunnel at (976, 1068) and (978, 1074), 1 px from the points named. The dashed sides, the ledges, the two tree trunks and the clearing's north and south walls keep their course.
- **tunnels-dashed**, **temple-broken-stairs**: done in the last run, unchanged.

## The ticket
- Entrance signs (#910): I changed nothing for them. My role guide and the style guide pages I have name no work on signs for the cartographer. All 12 exits are open and reachable in the drawing.

## Unsure
- Whether the signs need anything from the drawing: nothing in my folder describes them.
- In the last run I took the tunnel mouths from the texture map and checked only a few in 3D.
- Whether people inside the eastern and southern temples can drop out over the ledges at their fronts comes from the data and was not tried in the game.

## Still open from before
- `svgq finish` still says NOT OK for two checks. Lint names four loose ends, all ledges that end in the open in the swamps and at H-8. Drops lists 589 places with no line beside walked floor (594 before this round). I did not go through that list again.
- The south-western corridor of the south-eastern temple, ending at (1235, 1509), has no zone line in the data and is drawn closed.
- The pits at the six dead ends and the two cave ends have no floor in the data below. If they lead to another zone, they are holes.
""")
