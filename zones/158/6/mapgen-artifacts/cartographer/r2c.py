import json
h=json.load(open('out/handoff.json')); T={e['id']:e for e in h}
T['shaft-hole']['text']=T['shaft-hole']['text'].replace(' Its line is of the built class because the curb is an even circle.','')
T['tower-wall-foot']['text']="The ring's outer line is a circle of 51 px, as on the game map. The foot of the wall beside the ramp swings between 47 and 53 px from the centre, so the line lies up to 4 px off it. The traced lines follow the shelves above and lie further out."
T['pillars-left-out']['text']="The small round pillars along the hall's wall, the shallow scallops of the corridors and the widening of the corridor by up to 6 px near x 1110 to 1130 are left out on purpose: the walls run straight or in one curve past them."
T['pillars-left-out']['applies_to']['box']=[1073,832,1600,1166]
T['corridor-steps'].update({'for':['decorator','reviewer'],'text':"The corridor climbs from -19 to -16 yalms going east, between about x 1090 and x 1132. For F003: these are low steps, not a smooth slope. The base heights rise by about 0.25 yalm every 4 px with flat treads between, and mg view from (1080, 1024) at yaw 90, pitch -5 shows some ten steps across the corridor. The floor is plain in the drawing. The game map has lines across the corridor near x 1095, 1138 and 1216; the last is where the door _4e1 stands."})
T['even-tone']['text']="The tone's points are set to -1000, -16 and 1000 yalms on purpose, so that the whole map has one shade. With narrower points a jagged edge of tone lies across the ring, where the levels are divided and not where the ramp has a step."
h.append({"id":"one-outline","for":["reviewer"],"text":"wall-1 is one line from the north corridor round the hall's west side, the corridor and the ring to the south-west corridor. Cut into several lines, compose breaks its curves into short straight pieces.","applies_to":{"box":[970,832,1396,1140]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The whole map is laid stone now: both floors are rm-f-floor_built and every wall is rm-s-wall_built. The ring is a circle as on the game map, the hall's bays are even curves and the corridors are straight. wall-6 and wall-7 are now part of wall-1, so that the curves stay clean in the finished map. The doorway of F001 is as it was.","changed":["floor-1","floor-2","wall-1","wall-2","wall-3","wall-4","wall-5","wall-6","wall-7","wall-8"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Upper Delkfutt's Tower, map 158/6, r2

There are no remarks.

## This round

- F002, fixed: floors and walls are built, as on the other maps of the tower. The ring is a circle, the hall's bays are even curves and the corridors are straight. wall-6 and wall-7 went into wall-1.
- The doorway of F001 is unchanged.
- The tone's points are wider (-1000, -16, 1000), as the joined outline brought a false edge of tone back into the ring.
- The brief changed only by the corrected handoff and the settled finding F001.

## Drawn

- The tower as one ring with an open shaft, as on the game map.
- The corridor east with its doorway, the whole hall and its five corridors. The game map draws only the start of the hall.

## Moved or left out on purpose

- The ring's circle lies up to 4 px off the foot of the wall, which is not quite round.
- Left out: the pointed tips past the corridor ends, the short lines inside the ring, the seam in the north, the small pillars along the hall, the scallops of the corridors and the slight widening of the corridor near the tower.
- The five corridor ends stay open, where the data ends.
- The tone is even, so the map does not show by tone that the tower climbs.

## Unsure

- F003, for the decorator, calls the corridor near the tower a smooth slope. The heights and the 3D view show low steps of about 0.25 yalm there. The handoff corridor-steps has the evidence.
- Hole or pit: walked floor lies at the bottom of the shaft, so it is a hole, but a curb of 1.2 to 1.4 yalm runs round it.
- Whether players ever get into the hall.
- Whether the editors want the tower's climb shown in some way, such as a label.
''')
