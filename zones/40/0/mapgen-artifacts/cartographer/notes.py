import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='i9-way-closed':
        e['applies_to']['box']=[1128,1098,1198,1218]
        e['text']="Place 7, remark gone-exit-i9, finding F003: a plank fence stands under the gate from rock to rock, without a gap, and the simulated walker does not cross it. The way is closed along it by one wall line at y 1104, from (1131,1102) to (1162,1105). Everything south of it, to y 1216, is gone from the drawing: floor and walls, with nothing paler in their place. Nothing else belongs there either: no decoration, name or arrow. The game map still draws the way to about y 1155; the difference is meant. No exit label. The data's marker dynamis_threshold at (1142,1110) now lies about 6 px behind the wall; it is set by hand and not exact. This replaces what earlier handoffs said of the fence."
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F003","reply":"fixed","text":"The fence closes the way, as you say: in 3D from both sides it stands from rock to rock without a gap, and I know of nothing that shows people can pass it. wall-tb7e8e now runs from (1131,1102) along the fence at y 1104 to (1162,1105), where it meets wall-te83aa, the east wall. South of it floor-1, the rest of wall-tb7e8e and wall-tdef4f are gone, with nothing in their place. The west join is at (1131,1102), a point the wall already had. wall-te83aa lost its first point, (1158,1108), which lay behind the new line.","changed":["wall-tb7e8e","wall-te83aa","wall-tdef4f","floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report: 40/0, Dynamis - Buburimu, r0

The map is an alternate of 118/0. This round answers one finding, at I-9. Nothing else in the drawing changed.

| item | what I did |
|---|---|
| F003, gone-exit-i9 | A plank fence stands across the way under the gate, from rock to rock. The way now ends there with one wall line at y 1104. The floor and walls south of it, to y 1216, are gone. |
| gone-exit-d7 | Unchanged: closed at the new rocks, at about (559, 853). |
| gone-exit-f6 | Looked at again in 3D, unchanged: from the tunnel's mouth, open ground runs on south past the new rocks, so they do not close it. The tunnel ends at about (719, 672) with a dashed line. |
| `wall-t47443`, F-9, listed as not carried over | Unchanged: it already has the pale line that its neighbours have. I could not compare it with the original's drawing, which is not in my folder. |

## Unsure

- I-9: the table of differences does not list the fence, so the original may have it too, on a way that people use there to reach their exit. I could not look at the original's geometry. If the fence can be passed in the event, the way should come back.
- I-9: the marker `dynamis_threshold` at (1142, 1110) now lies about 6 px behind the wall. The brief says the drawn floor must hold such points, but also that this one is set by hand and not exact. If players really arrive south of the fence, the closing is wrong. An editor who knows the event can settle both points.
- F-6: the barrier data marks most of the ground in front of the tunnel, and the brief lists the tunnel's floor as floor no path reaches. The 3D views show an opening, so I kept the tunnel. If players cannot get in, it should go.
- The game map differs on purpose: it still draws the ways at D-7 and I-9, and shows no tunnel at F-6.

## Checks

I looked at the composed map whole, and at I-9 enlarged beside the game map. `svgq finish` finds no loose end and no cut-off floor that the original does not have too. It lists 16 short drops beside walked floor with no line, the tallest 1.3 yalm, none at I-9. I did not work through them, as the drawing outside the table is approved.
""")
