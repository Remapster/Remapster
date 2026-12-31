import json
p='out/handoff.json'; h=json.load(open(p))
i=next(k for k,e in enumerate(h) if e['id']=='stairs-top')
h[i]={"id":"west-door-exit","for":["decorator","reviewer"],"applies_to":{"box":[960,960,1232,1090]},
"text":"The door across the west corridor at x 1216 is an exit to Upper Delkfutt's Tower, as the remark west-door-exit asks: two short walls with an opening from y 1015 to 1033, and behind it only the start of the way (floor-5, context, to x 1174), which fades out. The rest of the corridor and the spiral stairs at H-8 are left out on purpose, though the data has floor there and the game map draws them pale. No steps, dashes or door symbol belong there. The brief's exit table and exits.json do not list this exit, so its label and arrow do not come by themselves."}
for e in h:
    if e['id']=='stairs-seen':
        e['text']="Floor that climbs, left plain here. Steps show in the bends F-9, H-9 and J-10, and in the way from K-6 to K-7. The steps behind the gate _543 and those behind the west door (I-8, H-8) are left out with their floor."
    if e['id']=='plain-walls':
        e['text']="The walls bulge by about 1 yalm every few steps, and small pillars stand along the halls. All of that is ruled straight or round on purpose. The reports of low drops along the bends are the foot of the leaning wall."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# 184/15 Lower Delkfutt's Tower, basement: cartographer, r0 of the regeneration run

**Remarks**
- west-door-exit: done. Everything west of the door at x 1216 is gone: the rest of the corridor and the spiral stairs at H-8, with floor, walls, ledge and dashed line. Two short walls (wall-20, wall-21) make the doorway, open from y 1015 to 1033. Behind it lies only the start of the way, to x 1174, which fades out. The walls of the corridor to the great hall end at the door.
- behind-gate-543-corridor, behind-gate-543-stairs: as in the last run, nothing changed.

**Findings**
- None open. F001 was about the ledge on the spiral stairs; it has gone with the stairs.

The rest of the drawing is as it was.

**Left out or moved on purpose**
- The bulges of the wall (about 1 yalm) and the small pillars along the halls.
- The pale outline of the tower on the game map: this map has no geometry for it.
- The game map draws the way at the gate _543 about 30 px further south, to y 825. The remark puts the wall at the gate.

**What the checks still report**
- The gate _543 as narrow, and drops with no line behind it and behind the west door: all follow from the remarks.
- The short walls beside the doors, six at the cells and two at the west door: meant.

**Unsure**
- The brief and exits.json do not list the exit at the west door. Its label depends on the decorator.
- Whether 184/1 closes its side of the passage at (1024, 703) too. That map is not in this folder.
- Whether the lines meet those of 184/1 exactly at (768, 1088).
- Whether Upper Delkfutt's Tower shows the corridor and the stairs, as the remark says. That map is not in this folder either.
""")
