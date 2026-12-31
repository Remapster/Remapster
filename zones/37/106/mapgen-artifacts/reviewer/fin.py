import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Two mirrored halls joined by an arch, each with a corridor to a teleporter room. Walls, ledges, openings, platforms and shafts agree with the heights and the floor data, and the ways can be followed. Two blemishes are left: the arms of the platforms stop short, and the ledges end in two ways beside the ramps."
d['coverage']['G-10']="platform light, shaft brown, south-east pier right; the south piece keeps full lines, as reachable.geojson does not call it out of reach; the south arm is raised under F-9"
d['coverage']['I-10']="mirror of the west room; door _11v is a point on the platform without height, so no line is right; the south arm is raised under F-9"
d['new']=[
{"role":"decorator","cell":"F-9/d4","box":[796,1187,828,1212],
 "ids":["west-arm-nw","west-arm-ne","west-arm-s","east-arm-nw","east-arm-ne","east-arm-s"],
 "severity":"low","category":"missing","title":"The platform arms stop at the shaft, though they cross the sloping floor",
 "text":"Each arm is drawn only over the shaft. In the 3D view it runs on over the sloping floor to a pillar at the outer wall. The heights show its top at 81.8 yalms over a slope of about 79: at x 806 from y 1195 to 1201, and the same at (922, 1198), (864, 1300), (1126, 1198), (1242, 1198) and (1184, 1300). The map shows bare floor there, so nobody sees that something stands across it. Right: each of the six arms goes on in the same width and style to the outer wall, as a landmark over the floor. No wall is asked for: the floor data keeps a way past the arms. Also in: G-9, G-10, I-9, J-9, I-10."},
{"role":"compose","cell":"G-7/c1","box":[906,794,928,850],
 "ids":["ledge-1","ledge-2","ledge-3","ledge-4","ledge-tb7f0f","ledge-tc31e9"],
 "severity":"low","category":"design","title":"The two ledges beside each ramp end differently",
 "text":"At each of the four ramps one ledge narrows to a point (ledge-1 to ledge-4) and the one opposite is cut off square (ledge-tb7f0f, ledge-tc31e9). The square ends lie close to the columns, which may count as a line they meet. W-10 keeps the ends at an opening wide, so both sides of a ramp should end alike, in full width. Also in: F-7, I-6, I-7, J-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of 37/106, Temenos

No finding of medium or worse. Two low ones: the arms of the platforms (decorator) and the ends of the ledges beside the ramps (compose).

## Routes

- West teleporter to the west hall: G-10, G-9, G-8, G-7. Clear: platform, bridge between the rails, corridor, open arch.
- West hall, upper way to the lower floor and back: G-7, G-6, F-6, F-7, F-8. Clear: the ramps at both ends are open and smooth in the heights, so the ledges need no red arrow.
- West hall to the east hall: G-7, H-7, I-7. Clear: the arch is open.
- East hall, upper way to the lower floor and back: I-7, I-6, J-6, J-7, J-8. Clear, mirror of the west.
- East hall to the east teleporter: I-7, I-8, I-9, I-10. Clear: door _115 is drawn as an opening.
- Round the west shaft: G-9, F-9, F-10 and G-9, G-10. Looks open as far as the south-west and south-east piers. The arms that cross the slope are not shown there: raised as low.
- Round the east shaft: I-9, I-10 and J-9, J-10. The same.

There is no game map, so nothing was compared with one.

## Unsure

- **Arms over the slope.** The models have a pillar, a low sill of about 0.7 yalm and a beam at 81.8 yalms across the slope. The floor data runs on past them. Whether a player gets through was not tried in the game. If not, the slope behind each arm is cut off and needs a line.
- **South piece of each teleporter room.** The piers cut it off from the rest of the slope, but the reachable data has it as reached in the east and doubtful in the west (because of the door). It keeps full lines for that reason.
- **West shaft, pit or hole.** The 3D view of the zone shows another teleporter room below, and the data has an unseen flat plane at 60 yalms that it calls reached. If people can drop there and walk on, it is a hole (W-11) and not a pit. The cartographer has asked the editors.
- **Door _115.** It is shut in the model. What opens it is not in the data.
''')
