import json
f='out/handoff.json';H={h['id']:h for h in json.load(open(f))}
H['west-rampart']['text']="New rampart from cliff to cliff, with a walk on top that players reach, drawn as a strip on floor-L1. It is about 3 px wider than in the data, so that the walk shows. The gate (door _2q2) is at 769,757. Two ramps lead up on the west side. They are smooth, without steps, so they are plain floor: draw no stairs. Only their feet are open, at about 760,730 and 764,783. Each ramp climbs south, turns, and comes back north to the walk. The hollow floor the data has inside the rampart is left out: no picture shows it."
H['new-gates']['text']="Three more new walls, each drawn as one line and open at its gate: H-7 (_2q3), H-9 (_2q4), K-11 (_2q5). In H-9 the cliff from the west and the ledge from the south both end on the wall at 1007,1072."
del H['side-cave-gone']
H['east-valley-closed']={"id":"east-valley-closed","for":["decorator","reviewer"],"text":"By remark east-valley-blocked the L-10 valley is closed at its mouth, x 1525, and all behind it is left out (E-11), the old covered way too. Fallen stones lie across the mouth. The game map still shows the valley: that is on purpose. Take out anything of yours that stood behind it.","applies_to":{"box":[1520,1260,1602,1336]}}
H['ground-behind-wall-gone']={"id":"ground-behind-wall-gone","for":["decorator","reviewer"],"text":"By remark ground-behind-wall-h9 the ground west of the new wall is left out (E-11). The map ends on the cliff in the north and on the new wall. The walkable data runs across the cliff, but it is 4 to 8 yalms high. Take out anything of yours that stood there.","applies_to":{"box":[950,1070,1007,1139]}}
H['exit-names-coast']={"id":"exit-names-coast","for":["decorator"],"text":"In my preview the coast line runs through the name of exit z2q6 (Garlaige Citadel [S], Map #2). The coast is the original's and stays, so the name has to move (ticket #92).","applies_to":{"box":[1170,1500,1370,1660]}}
json.dump(list(H.values()),open(f,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Both ramps now have the short built wall across the inner lane, with the floor's edge along it. The walls end at 763,729 and 767,783, 1 px short of the points you gave: the line's square end adds 1.5 px, and the opening would have shrunk to about 2 px. As drawn, about 3 px stay open, over the foot of the outer lane. 3D views of both ramps show the inner lane ending in a high wall.","changed":["wall-123","wall-125","floor-120"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 98/0, round r0

This run went on from the finished drawing. Only the places below changed.

## Remarks
- **east-valley-blocked** (L-10): done. A natural wall closes the valley from 1525,1266 to 1525,1273, and the floor and walls east of it are out. The 3D view shows the fallen stones from rock to rock.
- **ground-behind-wall-h9** (H-9): done. The cliff is one natural wall along the points of the remark, and the new built wall is as it was. The floor behind them and that piece of the west wall are out. The height map shows a rise of 4 to 8 yalms on each of the 11 lines I measured across the cliff. The remark says 5 to 8.
  - The ledge that runs south now ends on the new wall at 1007,1072. Before, it crossed the wall there.

## Finding
- **F001** (west rampart): fixed. A short built wall closes the inner lane of each ramp, and only the feet are open. The walls are 1 px shorter than proposed, so that the opening still shows.

## Regeneration ticket
- The names of the exits (#92) are the decorator's. My handoff names one that the coast runs through, exit z2q6.
- What the original changed is kept.

## Corrected in the handoff
- The two climbs on the rampart are ramps without steps. The last handoff called them stairs.

## Unsure
- The feet of the ramps are only about 3 px wide on the map, as in the data. They may be hard to see at normal size.
- The wall across the way at x 672 (E-6) stands on open ground. The data shows no obstacle there, only the end of the walkable floor.
- Exit z2q6 and the terraces in I-9 and I-10 cannot be reached from the other exits in the drawing: people can only drop down there. The approved original is the same, so I left it.
- The long white shapes in G-7 and I-9 to I-10 are not drawn, as on the original. I do not know what they are.
''')
