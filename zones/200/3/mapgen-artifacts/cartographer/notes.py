import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-passage':
        e['text']="Drawn open to 200/2: the metal door _5k9 stands across the whole width. The game map closes it. The floor of the way past it is marked data-covered=\"yes\", as the remark north-way-covered asks, so its two sides are dashed north of y 960 on purpose."
    if e['id']=='east-passage':
        e['for']=["decorator","reviewer","editor"]
        e['text']+=" Question for the editor: can people pass that wall in the game? If not, the way should end with a wall line at x 1280."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
r=open('out/report.md').read()
r=r.replace("There were no remarks and no findings.\n","""This run is for a regeneration ticket. There were no findings and one remark.

**Remark north-way-covered: done.** The floor of the way past the north gate, floor-3, now has data-covered="yes". In the preview its two sides are dashed north of y 960. Its shape and its open end are as they were. The 3D view shows the double metal door across the whole way. I did not see map 200/2, so I have not compared the two maps there.

Nothing else in the drawing changed in this run. The notes below are from the run of 2026-12-27 and still hold.
""")
r=r.replace("The 3D view of the zone shows a solid brick wall there, and the game map closes it.","The 3D view of the zone, looked at again in this run, shows a solid brick wall there, and the game map closes it. The handoff asks the editor whether people can pass it.")
open('out/report.md','w').write(r)
