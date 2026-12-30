import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='south-step']
h.append({"id":"south-step","for":["decorator","reviewer"],"meant":True,
"applies_to":{"box":[1112,1180,1128,1188]},
"text":"ledge-27 crosses the south tunnel from wall to wall on purpose: rubble makes a step here, about 1.1 to 1.5 yalm over most of the width, higher on the south side. People only arrive by exit z3z4 (Waughroon Shrine) and drop down to the north, so svgq.py reach calls that exit shut. The red one-way arrow (E-09) goes across this line and points north, from the south side to the north side. The tunnel is about 12 px wide between the middles of its walls, so the arrow has to be small. By the west wall the step is lower, about 0.8 yalm, but still a sharp edge."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F009","reply":"fixed","changed":["ledge-27"],
"text":"ledge-27 is a natural ledge line across the tunnel, from (1114, 1186) to (1126, 1182), along the front of the rubble. I looked for a smooth way up beside it and found none: the height map at half a px has a sharp edge from wall to wall, and mg view shows the rock right across. The edge is 1.1 to 1.5 yalm between x 1116 and 1123, and lowest by the west wall, about 0.8 yalm at (1115, 1185). Whether players can climb it there is not tried in the game; the data marks the exit as one where people only arrive."}],
open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("# Palborough Mines, map 143/3, round r2\n\n## This round\n","""# Palborough Mines, map 143/3, regeneration run, round r0

## This round
- F009, fixed: a natural ledge line (ledge-27) crosses the south tunnel at about y 1184, where rubble makes a step. There is no smooth way up beside it. Nothing else in the drawing changed.
- The ticket (#177): the red one-way arrow at the exit from Waughroon Shrine (I-10) is the decorator's. The handoff says where the step is and that the arrow points north.

## Last run, round r2
""").replace("## Round r1\n","## Last run, round r1\n")
r=r.replace("## Unsure\n","## Unsure\n- The step in the south tunnel is lowest by the west wall, about 0.8 yalm, which is under the 1 yalm people can walk up. It has a sharp edge there and the data says people only arrive here, so the line runs on to the wall. Not tried in the game.\n")
r=r.replace("`svgq.py finish` still names:","`svgq.py finish` calls the exit z3z4 not reachable, as ledge-27 shuts it from the north: that is meant. It still names:")
open('out/report.md','w').write(r)
