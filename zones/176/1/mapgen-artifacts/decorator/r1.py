import json
p='out/handoff.json';h=json.load(open(p))
h.append({"id":"stage-ramp-plain","for":["reviewer","cartographer"],"text":"The gap in the edge of the plank stage has no stair lines on purpose. The texture map and the 3D view show a short frame of crossed ropes there, about 8 px long, with no treads across the climb. I take it for the ramp the cartographer names; from the pictures alone it could also be a rope barrier.","applies_to":{"box":[376,646,390,660]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace('map 176/1, round r0','map 176/1, rounds r0 and r1')
s=s.replace('## Drawn\n','''## Round r1

The floorplan gained the edge of the raised stage in the plank chamber, with a gap for a rope ramp. It touches nothing of mine, and the decor and labels are unchanged. The ramp gets no stair lines: the pictures show crossed ropes and no treads.

## Drawn
''',1)
s+='- **Rope ramp**: the pictures show a frame of crossed ropes in the gap of the stage\'s edge. It could also be a barrier; I kept to the cartographer\'s reading.\n'
open(p,'w').write(s)
