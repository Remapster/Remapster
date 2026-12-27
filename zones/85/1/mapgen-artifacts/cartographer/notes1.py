import json
json.dump([
{"id":"F007","reply":"fixed","text":"Both ledges are drawn. ledge-75 goes round the hollow and is open to the west. ledge-76 starts on it at (1101, 1079) and follows the rock bank south and east. It ends at (1113, 1091), 2 px before the point you named: nearer to the river's wall, compose joined the two and shut the ground between them.","changed":["ledge-75","ledge-76"]},
{"id":"F008","reply":"fixed","text":"Each of the three lines ends 1 to 3 px earlier, on the water side: wall-46 at (532, 1054), wall-57 at (1200, 1320), wall-tc5eb6 at (1233, 1428). In the preview nothing shows on the land side any more.","changed":["wall-46","wall-57","wall-tc5eb6"]}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
h.append({"id":"abbey-hollow","for":["decorator","reviewer"],"text":"The hook-shaped ledge east of the abbey is the edge of a small hollow, about 3 to 5 yalms deep at its east end; one walks in from the west. The line that runs on from it is a rock bank of 1 to 2 yalms. It stops short of the river's wall on purpose: the ground behind it is open there.","applies_to":{"box":[1092,1068,1118,1094]}})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("round r0\n","round r1\n\n## This round\n- F007, fixed: the hollow east of the abbey and the rock bank beside it have their ledges.\n- F008, fixed: three thin bank lines no longer poke out past the shore wall.\n\n## Round r0\n",1)
open('out/report.md','w').write(r)
