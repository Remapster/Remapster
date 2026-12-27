import json,re
def dump(p,o): open(p,'w').write(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if l['id'].startswith('lift.'):
        n='@096' if l['id']=='lift.west' else '@095'
        l['note']=f'brief: lift {n} to 9/13 and 9/15; named Elevator by style guide E-10 (was Lift, finding F002). Beside its round room, about 9 px off the wall (F003): inside there is only the open shaft and the ring'
    else: l['note']='gamemap: printed at (957-1227, 1482-1592); same spelling in exits.json'
dump('out/labels.json',L)
H=[h for h in json.load(open('out/handoff.json')) if h['id']=='east-room-openings']
H+=[{"id":"lift-platforms","for":["reviewer"],"text":"The platform circles (radius 9, from finding F002) and the two names are not on the game's map. The names now read Elevator, as E-10 asks. By F002, 9/4, 9/13 and 9/15 say Lift: Z-01 wants one name in the zone, so those maps need Elevator too when they are next made. The names have no leader: one would cross the round wall, the edge of the shaft and the ring (N-11).","applies_to":{"box":[790,836,1258,956]}},
{"id":"floor-holes-no-arrow","for":["reviewer"],"text":"The two square holes in the side rooms have no red arrow on purpose (W-11, E-09); compose fills them. The game's map shows neither hole.","applies_to":{"box":[902,1030,1146,1082]}},
{"id":"stairs-corridor-end","for":["reviewer"],"text":"The corridor's stairs climb on past the zone line at y 1360 in the data, to about y 1396. The treads stop at the zone line on purpose: past it is only the fading piece of the way (E-02).","applies_to":{"box":[1075,1340,1101,1421]}}]
dump('out/handoff.json',H)
dump('out/replies.json',[{"id":"F003","reply":"fixed","text":"Both names stand further out, about 9 px clear of wall-1 and wall-2, at the same height and type size. They now read Elevator, as E-10 asks; that word is longer, so the offsets are -117 and 117 in place of the -91 and 91 meant for Lift.","changed":["lift.west","lift.east"]}])
open('out/report.md','w').write('''# Pso'Xja, map 9/12, round r0 of the regeneration

- No feedback on this map. Finding F003: fixed, both lift names stand about 9 px clear of the round walls.
- Labels: the lifts are named Elevator in place of Lift (E-10). The exit name stays where the game's map prints it; its arrow is 6 px shorter, so that the head no longer touches the grid line.
- Stairs, new (F-08): two flights with a landing between them on the west and the east stairs, and two in the entrance corridor, up to the zone line. The ends come from the height map and the texture.
- Holes and pits: nothing of the decor lies on them; compose fills them (W-11, W-12).
- Landmarks: the two lift platforms, as they were (F002). Water: none on this map.

## Unsure

- 9/4, 9/13 and 9/15 say Lift according to F002. Their drawings are not in the sandbox. The zone should have one name (Z-01).
- The lift names are over 40 px from the platforms and have no leader (N-10): it would cross too many lines (N-11). They read as the names of the round rooms.
- The openings of the East Room at (1056, 965) and (1082, 992) show a solid wall in 3D and are closed on the game's map. If they are shut, players cannot get to the east stairs from there. See handoff.json.
''')
