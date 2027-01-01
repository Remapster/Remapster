import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='one-way-crossings':
        e['text']="The two red arrows mark the banks of about 3.6 yalm that run right across the way (ledge-30, ledge-31). They stand at 45 % size, square to the ledge rather than due north, so that the whole head lies on the low ground of the chamber, clear of wall and ledge, and the tail on the high side in the south."
    if e['id']=='trees-of-the-middle-hall':
        e['id']='trees-of-the-halls'
        e['applies_to']={"box":[950,940,1180,1200]}
        e['text']="Two conifers are drawn, at the trunks in the west and east halls. Five more trunks have no stencil. At (977, 996), (1057, 990), (1016, 1064) and (1166, 996) it would lie over walls, corner steps or the mound, and the nearest clear spots are 17 to 26 px away. At (1022, 1182) in the south hall it would stand before the tunnel mouth (F008); a spot beside the mouth is about 20 px away."
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
 {"id":"F008","reply":"fixed","text":"tree-3 is left out, so the mouth and the ground before it are free. South of the trunk ledge-13 is in the way, and a spot beside the mouth would be about 20 px from the trunk, as far as the spots that were too far for the four other trunks (F007).","changed":["tree-3"]},
 {"id":"F010","reply":"fixed","text":"Both arrows stand at 45 % size and are turned square to their ledge: drop-west points north-north-east, drop-east north-north-west. The tail is on the high side in the south, the shaft crosses the ledge, and the whole head is on the low ground. Worked out from the lines of the drawing, the red shape keeps at least 3 px from every wall, and its head at least 2 px from the ledge it crosses.","changed":["drop-west","drop-east"]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 66/8, round r0

- **Ticket 1, F008, fixed:** the tree in the south hall is left out. It stood before the tunnel mouth, and no clear spot is near its trunk.
- **Ticket 2, the log bridges:** the lines are the cartographer's. They are in the drawing now: in the preview each bridge is closed towards the hall. Nothing of the decor touches them.
- **Ticket 3, F010, fixed:** both one-way arrows are smaller, 45 % in place of 65 %, and turned square to their ledge. Heads and tails are clear of walls and ledges.

The rest of the decor is as it was: two conifers, the barred jar, no water, no stairs and no labels.

## Unsure

- The south hall has no tree now, while the west and east halls have one each, though a trunk stands in all three.
- The arrows point about 20 degrees off north, across the ledge, and not straight along the way north.
""")
