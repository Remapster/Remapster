import json
h=json.load(open('out/handoff.json')); out=[]
for e in h:
    if e['id']=='boulders-left-out':
        e={"id":"free-rocks","for":["decorator","reviewer"],"text":"Eleven rocks stand free on the sand and have a closed outline with bare paper inside (W-08 on the dungeon page), though the game map leaves them out: wall-1 to wall-11. They are rock, no holes or pits, so they have no mark, and they need no stencil or fill. Six are the large boulders, at (824, 826), (590, 1222), (614, 1198), (1114, 1196), (1088, 1218) and (1021, 1426). Five are small steep cones about 10 px across, at (852, 821), (813, 851), (622, 1176), (1182, 1178) and (1075, 1193). This replaces the older note boulders-left-out."}
        out+= [e,{"id":"small-rocks-left-out","for":["decorator","reviewer"],"text":"Left as floor on purpose. Under 10 px across: the small rocks at (612, 1230), (1090, 1245) and (1024, 1469). Low stones that, by the height map, have a side people can step up: (1004, 403), (1132, 531), (1260, 876) and (1397, 1075). The mound at (1393, 992) in the low cave is a doubtful case: it stands 3.5 yalm over the sand to the east, but only about 1.2 yalm over the ground to the west, and joins a row of rubble."}]
        continue
    if e['id']=='rock-shoulders':
        e['text']="Thirteen shoulders of rock stand out from the walls, and the wall line goes round them on purpose. Three are from F002: near (1130, 664), (872, 1127) and (1046, 1511). Ten are from the remark more-rock-shoulders: near (995, 610), (1050, 738), (1180, 996), (866, 1048), (997, 1180), (1304, 1376), (1126, 1376), (998, 1446), (920, 1505) and (796, 1562). Their tops are no floor."
    if e['id']=='middle-passage':
        e['text']+=" That rock is about 11 px across and stands free, but an outline there would shut the doorway, so it stays out also under W-08."
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Kuftal Tunnel, map 174/2, round r0 of the run for #756

## Changed in this round

- **more-rock-shoulders**, done: the wall goes round all ten blocks of rock, by the points in the remark, and the floor's edge follows. The height map shows the rock face at all ten. All ways stay open.
- **Rocks that stand free** (the ticket, W-08 on the dungeon page): eleven have a closed outline with bare paper inside. Six are the large boulders the last run left out. Five are small steep rocks about 10 px across, found on the texture map and looked at in 3D or in the height map.

Nothing else on the map was changed.

## Left out on purpose

- Three small rocks under 10 px across, at (612, 1230), (1090, 1245) and (1024, 1469).
- Four low stones that have a side people can step up, by the height map: (1004, 403), (1132, 531), (1260, 876) and (1397, 1075).
- The rock in the doorway of _4u0, at (903, 1170). It is about 11 px across, but its outline would shut the door's opening (F001).
- As before: the holes high in the walls, two short traced lines on rock beside the wall (wall-t81877, wall-t3c668), and the tunnel beyond the first piece past Cape Teriggan.

## Checks

The checks for loose lines, ways and doors find nothing. The check for drops lists 35 short ones beside walked floor with no line, the tallest 1.8 yalm. They are the rubble at the tunnel mouths and two of the small rocks named above, and stay without a line.

## Unsure of

- The mound at (1393, 992) in the low cave has no outline. It is 3.5 yalm high on its east side, but only about 1.2 yalm on its west side, where it joins a row of rubble.
- The five small rocks are at the lower limit of W-08.
- The rubble at the tunnel mouths was measured at two mouths in an earlier run, not at each.
''')
