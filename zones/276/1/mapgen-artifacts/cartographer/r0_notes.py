import json
p='out/handoff.json'; h=json.load(open(p))
n={e['id']:e for e in h}
n['west-way']['text']="The exit to Outer Ra'Kaznar: the brief now lists it at (1118, 888), set by hand, without a zone line. The corridor is open: the data ends at x 1140, and the way runs on, fading, to x 1106 as on the game map. No wall stands across it. The label the ticket asks for (E-04) is the decorator's; the paper west of x 1106 is free for it."
n['shaft-platforms']['text']="Platforms with a funnel in the middle, at (468,440), (1364,440), (1620,504), (724,1336), (1556,1336) and (1428,1016). The brief now lists a \"Teleport to\" 276/2 at each of them, so they are taken as teleporters, not as holes to drop through (W-11). Drawn as plain floor, as on the game map and as the surveyor asks."
n['east-hall']['text']=n['east-hall']['text'].replace("The data has no walkable floor in the hall,","The data has no walkable floor in the hall, and in 3D it is a deep shaft with no floor at the corridor's height,")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"Already done in the last run, and checked again in this preview: the stub ends at y 1362 instead of 1370, in wall-48 and floor-5, and paper shows between it and the piece. The piece (wall-63) keeps its place. Nothing more was changed in this round.","changed":[]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 276/1, round r0

The drawing is unchanged in this round. It was checked against the ticket, both remarks and F002, and already fits them. Only the handoff, the reply and this report are new.

- **Ticket (#177)**: the west way in I-7 is open and fades out at x 1106. The brief now lists it as the exit to Outer Ra'Kaznar, at (1118, 888). The label is the decorator's; the handoff says so.
- **east-hall-draw**: drawn since the last run: platform, corridor and a plain square hall, open to the corridor.
- **bridge-piece-i11**: drawn since the last run at (1192, 1407), with pale lines. It has the shape of the data, which is longer than the small ring on the game map.
- **F002**: fixed in the last run. The stub ends at y 1362, and paper shows between it and the piece.

Settled since the last run:
- The six platforms with a funnel are teleporters to 276/2 by the brief's list of exits, so they stay plain floor.

Done on purpose:
- The floor of the hall is on the drawing layer floor-L1, though it is no upper level. On floor-L0 compose laid a false dark triangle over it.
- The thin square of the game map in the west is left out: it has no floor.
- The broken bridge pieces at (1124, 1064) and (1236, 1432) are left out: the game map does not show them.

What `svgq.py finish` still lists:
- 4 doors as "wall through": the door boxes are wider than the corridors, and the ways are open.
- 2 ways to 276/0 without floor, at (595, 782) and (1427, 654): they lie far below this map, as do the others in that table.
- 5 drops beside walked floor with no line, up to 2.7 yalms: four of 1 to 3 yalms long in the hall at E-3 and F-3, and one along the broken bridge piece at (1124, 1064). They were not looked at one by one, and are left as they were.

Unsure:
- The east hall: in 3D it is a deep shaft with no floor at the height of the corridor. It is drawn as floor because the remark and the game map have it so. Its tone says nothing about its height.
- The passages to 276/0 in the brief are judged by their height only.
""")
