import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='south-west-ramp': x['text']=x['text'].split(' If the wall line')[0]
h.append({"id":"wall-gaps","for":["cartographer","reviewer"],"text":"The traced walls have gaps where the cave wall goes on. Close them along the edge of the floor, in map units: the north and west side of the south-west tunnel, from (255, 267) to its mouth at (237, 280), where only a short piece is traced; the west side of the middle tunnel, (251, 241) to (253, 246); the south side of the north bend, (261, 212) to (266, 212); the west side of the south-east bend, (285, 282) to (285, 286). Only the six mouths stay open."})
json.dump(h,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("(8 lines instead of 11).","(8 lines instead of 11). Four gaps are left; the handoff names them.")
open('out/report.md','w').write(r)
