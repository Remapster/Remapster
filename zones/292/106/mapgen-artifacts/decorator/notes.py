import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='leaning-stone-upright':
        e['applies_to']['box']=[1300,898,1354,974]
        e['text']="The carved leaning stone is drawn upright, as seen from the east-south-east (F001), not as its plan. It is about as tall as in the game and reaches some 10 px past its plan to the east."
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"Redrawn after the 3D view from the east-south-east: the curved left side rises to one sharp tip, a slanting edge runs down to the right, and it is widest in the middle, narrower at the foot. Both bands follow the left curve. Same place; the tip is 8 px higher than the old top. The foot stays clear of the mound's line.","changed":["stone.leaning","stone.leaning-band"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
a,b=r.split('\n\n',1)
b=b.replace("There was no feedback, no finding and no game map; everything drawn comes","There is no game map; everything drawn comes")
r=a+"\n\n## This run\n\n- ticket-2026-12-31 and F001, the leaning stone: done. It is wider in the middle and ends in one sharp tip, its two bands follow the curved left side, and its foot is clear of the mound's line.\n- Nothing else was changed.\n\n## The map\n\n"+b
open('out/report.md','w').write(r)
