import json
p='out/handoff.json'
h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='root-hole-left-out':
        e['id']='root-outline-drawn'
        e['applies_to']={'box':[1230,1076,1258,1104]}
        e['text']=("The great root in the south-east chamber of the ring is now wall-15, one closed natural outline about 12 px across with "
            "bare paper inside and the floor taken out, as the remark root-outline asks. It is no hole and no pit, so it has no mark. "
            "The cartographer draws it now, so a root shape from the decorator (id roots, from F002) on the same spot would draw it twice. "
            "The floor goes on all round it.")
    if e['id']=='corridor-mouths':
        e['text']=("Corridors are 18 px wide and chambers 54 px across, on the edge of the walkable floor (F001). In 3D a door frame stands "
            "at the corridor mouths, also where the data lists no door, so short wall ends stick out on both sides there. The two doors of "
            "F003 now have ends 14 px apart and about 11 px clear in the preview, like the chamber mouths. At _pm2 each short end is a "
            "small U (wall-5, wall-6), 1 px wider than the others: compose cuts a plain 2 px end there, and makes a 3 px one too long. At the "
            "hall's south-east door the corridor's slanted wall (wall-ta7180) lies about 1.4 px further out, so that its short end stays.")
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed",
 "text":("Right. At _pm2 the ends stand at y 885 and 899, at the big hall's south-east door at (915, 1000) and (905, 1010): both 14 px "
   "apart and about 11 px clear in the preview, like the chamber mouths. With the ends only moved, compose cut them off and the doors "
   "became as wide as the corridor. So at _pm2 each end is now a small U of its own (wall-5, wall-6), 4 px wide in ink where the others have 3, "
   "and the corridor walls run through behind it. At the hall door the corridor's slanted wall and floor edge moved out by about 1.4 px."),
 "changed":["wall-1","wall-td21ae","wall-tcbfd7","wall-5","wall-6","wall-ta7180","floor-18"]}],
 open('out/replies.json','w',encoding='utf-8'),indent=2)
open('out/report.md','w',encoding='utf-8').write("""# Report, map 275/1, regeneration run, round r0

## Remark root-outline: done
The great root in the south-east chamber of the ring is one closed natural outline (wall-15) through the eight points of the remark, with bare paper inside. The floor is taken out inside it and goes on all round. It has no hole or pit mark. Nothing else in the chamber changed.

## Finding F003: fixed
- Door _pm2: the ends stand at y 885 and 899.
- The big hall's south-east door: the ends stand at (915, 1000) and (905, 1010).
- Both are 14 px apart and about 11 px clear in the preview, like the chamber mouths.
- With the ends only moved, compose cut them off. So at _pm2 each end is a small U of its own, and at the hall door the corridor's slanted wall moved out by about 1.4 px.

## Kept from the last run
- The big hall, seven chambers, the corridors and the three open passages.
- The ledge in the big hall along x 857 and y 953. The new list of drops (stops.geojson) also has a drop here with no way back up near it.

## Left out on purpose
- Plinth ends behind the hall's walls, the blocks on the slope, and the edge of the slope's top. The check of drops names the blocks.
- Two edges of 1.4 yalm in the hall's low corner, near (925, 983) and (887, 1020), which the same check names. They run close along the slanted walls.

## Unsure
- The root is drawn from the remark's points. The other five chambers with the same root are not in this folder, so I could not compare them.
- The ends at _pm2 are 1 px wider in ink than at the other mouths.
- The ledge in the hall goes against the surveyor's note and is not on the game map.
- F004 (the ragged tone border in the west corridor) is compose's and F005 (where walls stand against the floor data) is a question to the editors. I changed nothing for either.
""")
