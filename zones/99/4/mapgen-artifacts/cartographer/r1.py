import json
json.dump([
 {"id":"F002","reply":"fixed","text":"floor-17 now has data-covered=\"no\"; its shape is the same. In the preview the sides are solid and fade out from about x 1042, close to where the game map's fade. The zone view shows the same corridor going on east under the same ceiling.","changed":["floor-17"]},
 {"id":"F004","reply":"fixed","text":"floor-2 now runs 32 px north from the drop, from y 588 to y 556, with data-covered=\"no\". In the preview its sides go on solid and fade out. It ends where map 2's corridor turns east, so the straight piece is true to the geometry. The line at the drop (ledge-4) stays.","changed":["floor-2"]}],
 open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="way-to-map-2":
        e["text"]+=" Since F004 the way beyond is drawn from y 588 to y 556, where map 2's corridor turns east. That leaves 32 px of floor north of the line for the head of the one-way arrow of F003."
        e["applies_to"]["box"]=[980,552,1004,660]
    if e["id"]=="arena-kept":
        e["text"]=e["text"].replace("unchanged from the original.","as in the original; only the way beyond the north drop is longer (F004).")
json.dump(h,open("out/handoff.json","w"),indent=1,ensure_ascii=False)
r=open("out/report.md").read()
r=r.replace("""# Report: 99/4 Castle Oztroja [S], round r0

There was no feedback and there were no findings. `drawing.svg` is unchanged from the original's.
""","""# Report: 99/4 Castle Oztroja [S], round r1

There is no feedback. Two pieces of `drawing.svg` differ from the original's, both from findings of this round.

## Findings

| finding | what I did |
|---|---|
| F002 | `floor-17`, the passage to 99/3: `data-covered="no"`. Its sides are solid again and fade out. |
| F004 | `floor-2`, the way past the north drop: now 32 px long, y 588 to 556, with solid sides that fade out. It ends where map 2's corridor turns east. |

F001, the arena missing from the cut, is for the data. The drawing keeps the arena until that is decided.
""")
assert "round r1" in r
open("out/report.md","w").write(r)
