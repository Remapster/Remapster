import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='east-tower-over-room':
        e.update(id='east-tower-north-of-room',text="The east watchtower stands directly north of its room floor-15, not on its true place, so that the room and its west opening at door _1g0 show (F002). It rises over wall-7 on purpose, so its fill lies on that wall.",applies_to={"box":[1243,1081,1285,1121]})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
 {"id":"F002","reply":"fixed","text":"The tower now stands directly north of the room, its foot at y 1119, and rises over wall-7. The room floor-15 and its west opening are clear. The door drawn on the tower's south side is gone, as the way in is from the west; a window slit takes its place.","changed":["east-tower.body","east-tower.balcony","east-tower.door","east-tower.window"]},
 {"id":"F003","reply":"fixed","text":"thicket-12 now lies on the free land south of the arrow to Halvung, about (678,1017) to (741,1052). Its trees show in the preview, clear of the arrow, the cave and thicket-16.","changed":["thicket-12"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("r0\n\nNo remarks and no findings this round.","r1\n\n## Findings\n- F002, fixed: the east watchtower stands north of its room; the room and its west opening show. Its south door is gone.\n- F003, fixed: thicket-12 moved south of the arrow to Halvung; its trees show.\n- The two new rock steps in the big field touch nothing of the decor.")
s=s.replace("- The east watchtower covers the small octagon room at door _1g0. I chose the shape of the game map over the room.","- The east watchtower stands about 35 px north of its true place, so that its room shows.")
s=s.replace("Both named towers are drawn smaller than on the game map, so that they sit at their true places.","Both named towers are drawn smaller than on the game map, so that they stand at their true places.")
open(p,'w').write(s)
