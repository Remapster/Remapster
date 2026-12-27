import json
st=["stone.north-rock","stone.north","stone.south-rock","stone.south"]
json.dump([
{"id":"F001","reply":"refused","text":"The flight has steps; it is not a smooth ramp. mg view 178 4 --at 1070,897 --yaw 10 --pitch -35 --height 2.6 --filter detail shows separate treads with upright risers between the side walls. The height map climbs from -0.4 to 1.7 yalm in small jumps with level bits between them (at y 896: x 1066-1067, 1069-1070, 1072-1073); each step is only 2 to 3 px wide, so from above it looks like an even slope. F-08 asks for stair lines on stairs. If the platform is one model on all maps, Z-01 is met by the same four lines on the other maps' platforms. I have not seen those maps. If you still want the plain form for the whole zone, I will take the sixteen lines out.","changed":[]},
{"id":"F002","reply":"fixed","text":"Both standing stones are left out, with their rocks.","changed":st}],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('stone-')]
for e in h:
  if e['id']=='dais-stairs-na': e['text']+=" F001 calls it a smooth ramp; the 3D view from (1070, 897), yaw 10, pitch -35, height 2.6 shows the treads and risers."
json.dump(h,open('out/handoff.json','w'),indent=1)
