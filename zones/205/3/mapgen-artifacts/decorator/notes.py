import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-empty':
        e['id']='decor-one-arrow'
        e['text']=e['text'].replace("decor.svg and labels.json are empty on purpose.","decor.svg holds only the one-way arrow of tunnel-drop-g7, and labels.json is empty, both on purpose.")
    if e['id']=='no-arrows-shelf-ledges':
        e['text']="The 16 shelf ledges drawn for F001 (ledge-1 to ledge-16) have no one-way arrow, on purpose. By the cartographer's slope measurements, which I did not repeat, 14 of the shelves ease into a slope at an open end, so people get up as well as down. The two closed ones (shelf-closed-ne, shelf-closed-sw) can only be dropped off, and no known way leads up to them. ledge-17 in the tunnel at G-7 is another case: it lies across the way people walk, and has its arrow (tunnel-drop-g7)."
h.append({"id":"tunnel-drop-arrow","for":["reviewer"],"applies_to":{"box":[848,944,884,970]},
 "text":"tunnel-drop-g7: the red arrow at G-7 is small on purpose (size 0.45), as the tunnel is about 17 px wide there. It crosses ledge-17 at (871, 957) and points west; its head ends about 10 px from the pit's outline. The arrow is for the drop in the tunnel, not for the pit (E-09)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
new='''# Decorator, 205/3

## This run, round r0 (regeneration ticket)

- tunnel-drop-g7: done. The small red one-way arrow stands across the new ledge in the tunnel at G-7, pointing west, with the position and size the remark gives. In the preview it crosses the line, floor stays free on both sides, and its head is clear of the pit.
- Nothing else changed: no labels, no other decor. I looked at the preview of the whole cave beside the game map.
- The handoff said that the decor is empty and that no route depends on a drop. Both no longer hold, so I corrected them.

Unsure of: that nobody gets back up here rests on the test in the game that the remark reports. The height map shows higher ground on the tunnel side of the ledge, but stops.geojson has no drop at this line.

# The run before

'''
open(p,'w').write(new+t.split('\n',2)[2].replace('## Round r1','## Its round r1').replace('## Round r0','## Its round r0'))
