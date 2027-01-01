import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"slab-ledges-drawn","for":["decorator","reviewer"],"text":"Remark slab-ledges: four more short built lines stand in the open sand on purpose, ledge-1 at E-6 (677,787), ledge-2 at I-7 (1189,947), ledge-3 at G-9 (869,1171) and ledge-4 at C-10 (421,1331). Each is the west and south edge of a raised stone slab; the slab to the east and north is the high side. Both ends are open, as people walk round. They are no ruin entrances: no covered way, stairs, name or arrow belongs there."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F001","reply":"fixed","text":"The four ledges are back, at the points the editors' remark slab-ledges gives, which are the original's. This map's heights show the step under each line: about 1 to 1.5 yalms at the north end, 2 to 2.5 along the rest. Nothing else there is changed.","changed":["ledge-1","ledge-2","ledge-3","ledge-4"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## Remark desert-edge-from-125'); 
new='''# Report, 218/0, r0

Four short ledges are added, as the remark slab-ledges and finding F001 ask. Nothing else in the drawing is changed.

## Remark slab-ledges, finding F001

Drawn as open built lines at the points the remark gives. Measured in the height map of 218/0 (trim L0), from the slab down to the sand 2 to 4 px out:

| line | place | north end | at the bend | near the south end |
|---|---|---|---|---|
| ledge-1 | E-6 (677,787) | about 1.3 yalms | 2.5 | about 2 |
| ledge-2 | I-7 (1189,947) | about 1.3 yalms | 2.5 | about 2 |
| ledge-3 | G-9 (869,1171) | about 1.3 yalms | 2.5 | about 2 |
| ledge-4 | C-10 (421,1331) | about 1.3 yalms | 2.3 | about 2 |

- The high side is the slab, to the east and north, as the remark says. The texture shows the paved slab right beside each line.
- Both ends are open and the floor runs on under the lines. No covered way, trench or arrow came back.

'''
rest=r[i:].replace('## Remark desert-edge-from-125\n','## Remark desert-edge-from-125 (done in the last run, unchanged)\n')
j=rest.index('## Unsure')
rest=rest[:j]+'''## Unsure

- **The east side of the same four slabs** drops too, about 3 to 4 yalms into a small hollow, for instance at E-6 (688,784). It has no line, in the original neither. The remark says to change nothing else there, so I left it. An editor may want to decide.
- **The two ponds** in the brief's table "Hollows with water", G-7 (902,870) and E-9 (591,1180), are left out of the floor but have no wall line of their own. W-12 now asks for one. The drawing has them as the approved original does and no remark names them, so I left them.
- **The ten ledges at the ruin tips** are small, and the game map does not show them. They are drawn because people cannot walk up them (W-05).
- **The check for drops** still lists 675 with no line that the original does not have. I did not go through them in this run: the original is approved and this run is for the four ledges. The last run looked at the tall ones and found most outside the drawn floor.
'''
open('out/report.md','w').write(new+rest)
