import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pool-east-left-out':
        e['id']='pool-east-pond'
        e['for']=['reviewer']
        e['applies_to']={'box':[1256,900,1302,927]}
        e['text']=("The smaller east pool is now drawn as a pond with its edge, in the same classes as the west pool, on the shore of the cartographer's "
          "floor hole, as ticket-2026-12-31 asks (W-12, L-01). This replaces pool-east-left-out of 2026-12-23. The game map shows plain ground there, "
          "so this is a known difference from it. The brief lists the water as deep, its bed about 1.2 yalms under the floor beside it, and the texture map shows "
          "the same dark bed as in the west pool. The stalagmites in it are left out, as in the west pool.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, 142/1 Yughott Grotto, round r0

The run is for a regeneration ticket. It has one new remark for this role, and no findings.

- ticket-2026-12-31: done. The remark holds: the floor data has deep water at J-7 (1278, 912), and the texture map shows the same dark bed as in the west pool. The cartographer has cut the pool out of the floor. It is now filled as a pond with a thin edge, in the same classes as the west pool, and its outline is that of the hole. In the preview the two pools look alike.
- free-rocks-bare-paper: done in the run before, and still so. All 20 rocks have the paper colour.
- Everything else is unchanged: the west pool, the three exit labels with their arrows, no stairs. The label and decor checks report nothing.

## Unsure

- How deep the east pool is. The ticket names about 0.3 yalm. The brief has the bed about 1.2 yalms under the floor beside it, nearly the same as in the west pool (1.1), and marks both as deep. I went by the brief; the height map is empty inside both pools, so I could not measure it there.
- The game map shows plain ground at the east pool. That it is drawn all the same rests on W-12.
- Close up, a thin strip of floor colour shows between fill and outline on some rocks. At normal size I do not see it.
- The arrow to Ghelsba Outpost ends below the last letters of its label, not beside the text: the pool cave leaves no space at its tip.
- F003 once asked for grey-brown rocks so that this map matches 142/2. If the rocks there still have that fill, the two maps differ. I cannot see 142/2 from here.
''')
