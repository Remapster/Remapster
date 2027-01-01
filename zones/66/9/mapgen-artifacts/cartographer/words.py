import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='tree-trunks':
        e['applies_to']['box']=[903,911,1157,1238]
        e['text']=("The six small closed outlines stand for the trunks of very large trees, each about 4 to 5 yalms across. They are no pits. The game map does not draw them. "
        "For F002 and F003 four of them now stand beside their true place, so that the trees clear the ledges: wall-9 (tree-1) is at 907,915, was 918,895; wall-10 (tree-2) at 1153,915, was 1153,897; wall-11 (tree-3) at 1148,967, was 1139,963; wall-14 (tree-6) at 955,1234, was 955,1217. "
        "wall-12 at 1023,974 and wall-13 at 1086,1020 have not moved. Decorator: put the foot of each tree on its outline. If a tree ends up elsewhere or is left out, say so in your handoff, for the cartographer, with the spot: the outline and the opening in floor-1 must then follow.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
r=[{"id":"F003","reply":"fixed","text":"All four outlines are moved by the steps you gave, each with its opening in floor-1: wall-9 to 907,915; wall-10 to 1153,915; wall-11 to 1148,967; wall-14 to 955,1234. Each new spot is on the same flat ground or nearly so, and clear of every other line; the tightest is wall-14, about 5 px from the middle of ledge-114. wall-12 and wall-13 stay. I checked the outlines only, not the crowns, as the decor is not in my folder. The trees themselves move with F002.","changed":["wall-9","wall-10","wall-11","wall-14","floor-1"]}]
json.dump(r,open('out/replies.json','w'),indent=2)
t=open('out/report.md').read()
a=t.index('One remark, no findings'); b=t.index('## Kept from master')
new='''One finding, one remark, and the ticket. Only four trunk outlines and their openings in the floor changed.

## Finding
- F003: done. The outlines went by the steps the finding gives, each with its opening in `floor-1`:
  - `wall-9` (tree-1) from 918,895 to 907,915
  - `wall-10` (tree-2) from 1153,897 to 1153,915
  - `wall-11` (tree-3) from 1139,963 to 1148,967
  - `wall-14` (tree-6) from 955,1217 to 955,1234
  - `wall-12` and `wall-13` stay.

## Ticket
- The run of 2026-12-31 had moved none of the trunk outlines.
- The sides of the hut's deck (F001) and the trees themselves (F002) are the decorator's. In this drawing the terrace way at 1088,1062 is open.

## Remark
- winding-way-ledges-h9: was done in the run before, and is unchanged: `ledge-172` and `ledge-173` in the winding cave way at H-9. Both start at the wall and end free where the slope begins, so the way stays open.

'''
t=t[:a]+new+t[b:]
t=t.replace("the two new ledges, which end free on purpose, and two banks in the north yard, as before","`ledge-172` and `ledge-173`, which end free on purpose, and two banks in the north yard, as before")
t=t.replace("## Unsure\n","## Unsure\n- Four trunks now stand 10 to 23 px from where the trees really grow. That is the price of clear ledges.\n- Whether the crowns are clear at the new spots: the decor is not in this folder, so only the outlines were checked. The decorator should look at tree-6 and tree-1 most closely.\n- This folder has no `walls.svg`, and its trims are named L0 to L2 where the brief says `grounds` and `under-bridges`. It made no difference to this work.\n")
open('out/report.md','w').write(t)
