import json
f='out/handoff.json'; h=[e for e in json.load(open(f)) if e['id']!='dead-end-tone']; json.dump(h,open(f,'w'),indent=1,ensure_ascii=False)
f='out/report.md'; t=open(f).read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
r("There was no feedback and there were no findings.","""One remark, no findings.

## Changed this round
- **two-doors-are-walls**: done. A wall stands across the way at both doors: at F-4 (`wall-3`, y 480) and at C-9 (`wall-4`, x 444). The way and the room behind each have paler walls, the rock inside the loop at E-3 too; their floor stays as it was.
- Both walls stand at the doors' own places in the data, (796, 480) and (444, 1152). The remark's points are about 14 px off, on the side people come from.
- No other wall moved. All other rock doors are open, also the one near (709, 1212).

The rest of this report is about the whole drawing.""")
r("Yorcia Weald and the dead end are cut off by cliffs or by the river. That is so in the game.","Yorcia Weald and the dead end are cut off by cliffs or by the river, and the two parts behind the shut doors by their walls. All are marked as meant in the handoff.")
r("`doors`: 11 entries, all of them rieve","`doors`: 13 entries. Two are the shut doors, `_pi5` and `_7i5`. The other 11 are rieve")
r("All 57 ordinary doors are open.","The other 55 ordinary doors are open.")
r("over 200 without a line. I looked at the start of the list, tallest first, not at each one.","42 beside walked floor without a line, the tallest 5.2 yalms. I did not go through them again this round. In the last run I looked at the start of the list, tallest first.")
i=t.index("- The preview shades the dead end"); j=t.index("- Whether pressing")
t=t[:i]+"- Whether the two walls should stand at the doors, as now, or at the remark's points, 14 px nearer to the open side.\n"+t[j:]
t=t.rstrip()+"\n\n## Settled\n- The dead end at (1016, 1152) is now darker than the higher floor east of it in the preview, with the shadow on its own side. I took `dead-end-tone` out of the handoff.\n"
open(f,'w').write(t)
