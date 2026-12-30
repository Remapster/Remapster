import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
e=d['river-course-drawn']
e['text']="Remark river-course: where nobody can walk, both shores follow the game map, not the data, so they lie up to about 10 px off the texture. Since this run that includes the headland east of the North Landing (headland-left-out). The shores of the North Landing itself, west of (1046,1066), and its dock stay on the data. The river water needs the new shores as its edge."
i=h.index(d['narrow-shelf'])
h[i]={"id":"headland-left-out","for":["decorator","reviewer"],"applies_to":{"box":[1038,1038,1128,1080]},
"text":"F003: nobody gets to the headland east of the North Landing or along the foot of the cliff to it, so both are left out on purpose, with bare paper behind the shore. The landing closes at (1046,1066). For the decorator: the shore wall-t653f3 has moved by up to about 9 px between (1046,1066) and (1124,1072), onto the game map's line, and water.river still has the old points there. Its edge should now run (1046,1066) (1052,1071) (1060,1073) (1068,1071) (1072,1064) (1075,1057) (1082,1050) (1088,1045) (1095,1046) (1100,1053) (1103,1061) (1106,1071) (1114,1076) (1124,1072). Both ends are where they were. This replaces the handoff narrow-shelf."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"The landing now closes on its east side: floor-4 ends at (1046,1066), and wall-t03c99 runs from (1030,1073) by (1038,1073) to end there on wall-t653f3. The floor and the line east of that are gone. wall-t653f3 stays as one dark line to wall-tbeb37 at (1124,1072), with bare paper behind it. Between those two points it moved by up to about 9 px, onto the game map's line, as river-course asks. The handoff headland-left-out gives the decorator the new points for water.river and replaces narrow-shelf. The dock and the shore west of (1046,1066) have not moved.","changed":["floor-4","wall-t03c99","wall-t653f3"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 2/2, Carpenters' Landing, r0

## Finding F003 and the regeneration ticket (#323, the bay at (1088,1057))
- **Headland taken out:** nobody gets to the headland east of the North Landing. The reached floor ends at about (1041,1067), and past it the data has only steep rock at the foot of the cliff. The game map leaves the headland without floor colour too.
- **Landing closed:** its floor (`floor-4`) and south wall (`wall-t03c99`) now end at (1046,1066), on the shore.
- **Shore moved:** from there to (1124,1072) the shore (`wall-t653f3`) follows the game map, up to about 9 px from where it was. It is one dark line with bare paper behind it.
- The ticket's other three places are on map 1, not here.

## Remark river-course
- Kept, and now carried out on the headland as well. The landing stays on the data, and the east bank stays left out.

## Remark west-bank-strip
- Kept as it was: only the dark shore is drawn from I-9 to J-9.

## Unchanged
- Everything else. The drawing differs from the last one only in the three shapes named above.

## For the decorator
- `water.river` still has the old points round the headland. The handoff headland-left-out lists the new ones. Until it follows, the water and the shore do not match there.

## Checks
- The four loose ends are the open ends of the river.
- The ways to 2/1 with no floor are cliff tops, the river bed and the banks left out. The handoff names them as meant.
- The door _02u belongs to the ferry and needs no opening.
- The check lists 53 drops with no line beside walked floor, the tallest 7.1 yalms. They were not looked at one by one, because remark west-bank-strip wants the rest to stay as it is.

## Unsure
- At the north end of the landing, round (1050,912), the floor runs out in a thin point that `reachable.geojson` has out of reach. The game map colours the landing to about there, and no finding names it, so it stays.
- The game map is coarse, so the headland's shore is read from it to about 2 or 3 px.
- The drawing of 2/1 is not in this folder, so the join was not checked against it.
- The east shore south of about (1295,1147) is not on the game map. It is a smoothed form of the data, and past y 1184 it is by eye.
""")
