import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='rocks-filled':
        e['text']=("All twenty rocks with a closed ledge (rock-1 to rock-19 and rock-long) are filled with the paper colour, rm-f-paper, "
        "as the remark free-rocks-bare-paper asks (W-08). This replaces the rm-f-rock of F003, so map 142/2 may still show its rocks in the old "
        "grey-brown; I could not see that map from here. The game map leaves these rocks out. Each fill lies about 1.5 px inside its ledge, because "
        "compose lays it over the line: when a ledge moves, its fill has to follow. The rock pillars have no floor and no fill, so they show paper too.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, 142/1 Yughott Grotto, round r0

The run is for a regeneration ticket. One remark was open for this role, and no findings.

- free-rocks-bare-paper: done. All 20 rocks that stand free in the caves (rock-1 to rock-19 and rock-long), the small ones too, are now filled with the paper colour, `rm-f-paper`, in place of `rm-f-rock`. Their shapes and outlines are unchanged. In the preview they look like the rock pillars and the rock outside the caves, no longer like holes.
- Everything else is unchanged: the west pool as a pond, the three exit labels with their arrows, no stairs. The label and decor checks report nothing.

## Unsure

- F003 once asked for the grey-brown fill so that this map matches 142/2. If the rocks of 142/2 still have it, the two maps now differ. I cannot see 142/2 from here.
- Close up (zoom 6), a thin strip of floor colour shows between fill and outline on some rocks. At normal size I do not see it. The fills stay 1.5 px inside the outline, because compose lays them over the line.
- The two pools look alike in the texture map, but only the west one is drawn as water. The game map shows plain ground at the east one, and the floor would first need a hole there.
- The arrow to Ghelsba Outpost ends below the last letters of its label, not beside the text: the pool cave leaves no space at its tip.
''')
