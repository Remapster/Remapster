s=open('scratch/labels.py').read()
import re
s=re.sub(r"L\['exit.zone_line:z1pe'\]\['arrows'\].*\n","",s)
s=s.replace("(538,1036)","(541,1034)").replace("[305,912]","[311,912]").replace("(859,676)","(859,677)")
open('scratch/labels.py','w').write(s)
t=open('scratch/build.py').read()
t=t.replace("(1850,0),(560,0),(640,170),(710,320)]","(1850,0),(0,0),(0,250),(250,270),(450,300),(620,350),(700,400)]")
t=t.replace("900,690 990,790 1060,790 1020,640'","895,640 940,685 1000,690 995,580'")
t=t.replace("subprocess.run(","""arrow='<path id="exit-arrow.z1pg" class="rm-f-label" data-layer="decorations" d="M551,1264 L578,1264 L572,1257 L593,1265 L572,1273 L578,1266 L551,1266 Z"/>'
subprocess.run(""",1).replace("'vozold':small","'vozold':small+[arrow]")
t=t.replace("['git','checkout','--','out/decor.svg']","['git','checkout','286dda0','--','out/decor.svg']")
open('scratch/build.py','w').write(t)
import json
H=[{"id":"exit-names","for":["reviewer"],"text":"Navukgo Execution Chamber (z1pi, z1pk) stands on Vozold Island below its two tunnels. No place near them holds its three lines between two grid lines clear of coast, canyon and tunnels, so the grid line y=1088 runs through the last line. In the strait it would stand right under the Halvung of z1p6 and read as one name.","applies_to":{"box":[448,970,634,1106]}},
{"id":"vozold-volcano-over-tunnels","for":["reviewer"],"text":"The volcano stands where the game map draws it, over the covered ways to Navukgo. Its faces are left out where they would hide the dashed sides.","applies_to":{"box":[338,836,660,1000]}},
{"id":"shared-halvung-arrow","for":["reviewer"],"text":"z1pe and z1pg share one label. A label holds one arrow only, so the second one is a shape in decor.svg, exit-arrow.z1pg.","applies_to":{"box":[548,1160,752,1284]}},
{"id":"way-without-name","for":["cartographer","reviewer"],"text":"The covered way north of (1454, 712) is drawn past the edge and fades out at (1488, 658), but exits.json has no exit there, so it has no name and no arrow. Is it an exit, or should the way end sooner?","applies_to":{"box":[1446,648,1494,716]}},
{"id":"ramparts-have-ramps","for":["reviewer"],"text":"The ways up to the round turrets are smooth ramps in the texture and in 3D, so there are no stair lines. The small circle in each turret is the raised round block in its middle. I found no stairs on this map.","applies_to":{"box":[916,940,1202,1108]}}]
json.dump(H,open('out/handoff.json','w'),indent=2)
