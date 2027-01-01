import json
p='out/handoff.json'
H=json.load(open(p))
for e in H:
    if e['id']=='doorway-east-hall':
        e.pop('meant',None)
        e['for']=['decorator','reviewer']
        e['applies_to']={'box':[1140,1004,1164,1032]}
        e['text']="Settled by the remark one-way-doorway (Bev, 2026-12-31): the wall between the east corridor and the east hall opens at y 1018, x 1146 to 1158, and the line is cut there, 12 px from wall end to wall end. People pass from the corridor in the south to the hall in the north, and not back. By E-09 the decorator draws the red bar across the gap and the short red arrow north from it. The data lists no door here, and the 3D view shows a brick wall behind the frame: the opening rests on the remark."
json.dump(H,open(p,'w'),indent=2);open(p,'a').write('\n')
open('out/report.md','w').write("""# Report: 9/105, round r0 (regeneration ticket)

## Remarks
- `one-way-doorway`: done. The wall south of the east hall (I-8) is cut at y 1018 from x 1146 to 1158. The line `wall-t1f3d5` is now two pieces, `wall-t1f3d5.1` and `wall-t1f3d5.2`. Nothing else in the drawing changed. The bar and the arrow are the decorator's (handoff `doorway-east-hall`, no longer a question).

No open findings. The changes on master to the decorator's feedback ask nothing of this drawing.

## Left out on purpose, as before
- The floor south of both exits to The Shrouded Maw (handoff `ends-at-exits`): my reading of E-02. It goes against the reachable data, which knows no exits.
- Pilasters, pillar feet and the low steps round the rift.

## Unsure
- `doorway-east-hall`: the game's data shows no door there and a brick wall behind the frame. That it opens, and which way, rests on the remark alone.
- `lift-rift-hall`: whether the lift to 9/16 comes down to this floor.
""")
