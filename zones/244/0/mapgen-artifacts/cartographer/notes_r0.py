import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='pit-beside-street':
        e['for']=['decorator','reviewer']
        e['text']="The long narrow shape west of room 445 is an open shaft about 10 yalms deep, drawn as a pit (W-12, remark shaft-as-pit): wall-taa00b is closed and has data-pit, and compose fills it brown. Its bottom is paved, but the data has no floor people walk on there. Its short north side lies on the end of the yard's ledge on purpose. The game map has it without a fill. Add no fill by hand, and keep names and gold off it."
h.append({"id":"bridge-name-room","for":["decorator","reviewer"],
 "applies_to":{"box":[790,850,965,1050]},
 "text":"For the name Artisan Bridge (N-03, the reason for this run): the clear street between the west wall (wall-tc2e3c) and the line of the yard and the pit is about 58 px wide, measured across it. It runs at 60 degrees, down to the right. Its middle line passes through about (867,951). North of the two piers about 180 px of its length are free; between the piers, at about (910,1033), only some 25 px of the width are. The game map sets the name along the street too, and runs it on past the piers."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("First round: no feedback and no open findings.\n","""A run for a regeneration ticket, on the finished drawing. No open findings.

## This run
- Remark shaft-as-pit: done as written. wall-taa00b is one closed line with data-pit, and compose fills it brown. The floor round it is as it was. In 3D the shaft has a paved bottom, and the data has no walked floor there, so it is a pit and no hole.
- The ticket (N-03, the type of the name Artisan Bridge) is the decorator's. Nothing in the drawing changes for it. The handoff gives the clear width and length of the street there.
- Nothing else is changed. The sections below are from the last run and still hold.
""")
r=r.replace("the pit at (938, 1025) carry","the pit at (938, 1025) carry")
open('out/report.md','w').write(r)
