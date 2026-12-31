s=open('scratch/build.py').read()
s=s.replace('''domefloor="M1014,742 L1017,735 L1024,732 L1031,735 L1034,742 "+"L"+" L".join(dome.split())+" Z"''','''domefloor="M1014,742 A10,10 0 0 1 1034,742 L1042,742 A18,18 0 0 1 1006,742 Z"''')
s=s.replace('''"M"+" L".join(hole.split())+" Z"''','''"M1014,742 A10,10 0 0 1 1034,742 A10,10 0 0 1 1014,742 Z"''')
s=s.replace('''"M1034,742 L"+" L".join(dome.split())+" L1014,742"''','''"M1034,742 L1042,742 A18,18 0 0 1 1006,742 L1014,742"''')
open('scratch/build.py','w').write(s)
import json
B=lambda i,f,t,b,**k: dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
json.dump([
B("rubble-closed",["editor","decorator","reviewer"],"The heap of fallen stone fills the west corridor from wall to wall, so by E-01 a wall line closes the way at its south foot, and the corridor north of it is drawn as a part nobody can reach (F-03, pale lines). Not certain: reachable.geojson counts the north part as reached, and in the height map a slope just under 45 degrees leads up over the slabs on the west side (about 2.4 yalms), with a drop behind it and no such slope back. Editor: can people climb over the heap in the game? If so, the line wall-2 goes and the walls behind it get full strength. Decorator: the heap itself, y 1012 to 1048, could have rocks.",[883,1010,909,1050],meant=True),
B("north-end",["reviewer"],"The west corridor ends in a black opening at y 960. No exit or passage is listed there, so a wall line closes it (E-01). It lies behind the heap and is pale with the rest.",[880,952,912,968],meant=True),
B("dome-hole",["editor","decorator","reviewer"],"North hall: the half ring is the stone dome, about 3 to 4 yalms high, bare paper inside. The circle is the round hole in the floor under it. The data has only the south half of the dome and nothing below the hole, on any map of the zone, so the circle has no hole or pit mark (W-12). Editor: what does one see there in the game: a whole dome that covers the hole, a dark shaft, or a spiral stair with a way on? The door with a crystal is on the south side of the dome, at (1024, 759), and is not in the brief's doors; no opening is drawn there. The dome may need a landmark to make sense.",[1004,730,1044,762]),
B("lift-gate",["editor","decorator","reviewer"],"Door _i9f, 8 yalms wide, stands free on the north edge of the lift plate at (1024, 1011), with no wall beside it and no mesh of it in the 3D pictures. From its place it is probably a gate that shuts while the lift is away; that is a guess from its position. The way is left open and no line is drawn. Editor: does it need a marker?",[1008,1006,1040,1016]),
B("lift",["decorator"],"The lift up to map 9/4 is the round plate at (1024, 1024), about 26 px across, plain floor here (E-10: label Elevator). Four slim pillars stand round it at about (1012, 1012), (1035, 1012), (1012, 1035), (1035, 1035). They are left out as walls, being under 9 square yalms (W-08). The rings in the floor are steps of up to about half a yalm.",[1000,1000,1048,1048]),
B("platform",["decorator","reviewer"],"Solid stone platform, 2.5 yalms high, on floor-L1, with its ledge open only at the stairs. The two short lines to the west are the sides of the stairs. The way out to Beaucedine Glacier is a teleport on its top, near (1158, 1152): there is no way beyond to draw, so nothing is in context. No walls run under it.",[1130,1136,1174,1168]),
B("stairs",["decorator"],"Stairs, left as plain floor. West bend: one flight between x 912 and 948, y 1139 to 1165, going down to the west; one between y 1090 and 1138, x 883 to 909, going down to the north. Platform: about seven steps, x 1131 to 1145, y 1146 to 1158, going up to the east. North hall: two or three low steps at x 1017 to 1031, y 713 to 722, up to the north.",[883,1088,1172,1166]),
B("door-09r",["reviewer"],"Door _09r at y 960 is an opening. It is 21.6 px wide in a corridor of 26 px; the frame's 2 px on each side is left out, as it would vanish in the wall lines.",[1008,952,1040,968]),
B("pillars-left-out",["decorator","reviewer"],"The half-round pilasters along the corridors and the exit chamber are about 1 yalm deep and are left out (W-07). The five larger half-round pillars at the wall of the north hall are drawn. Four free pillars in that hall, at (1001, 729), (1046, 729), (1001, 755) and (1046, 755), are under 9 square yalms and left out (W-08).",[883,700,1186,1186])],
open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Cartographer, map 9/103 (Pso'Xja), round r0

First drawing. No remarks and no findings to answer. The map has no game map; shapes come from the geometry, heights and 3D pictures.

## What is drawn
- North hall, long corridor, hall of the lift, the crossing corridor, the exit chamber with its platform, and the west corridor. All of it is laid stone: built walls and laid floor.
- The walls along both flights at the west bend were missing in the traced lines. They run straight on, and the outer corner is square.
- The platform at I-9 has a ledge on every side but the stairs. No walls run under it.

## Moved or left out on purpose
- The traced line at door _09r: it is the door, an opening.
- Pilasters about 1 yalm deep, small free pillars, low floor rings, cornices and the rim of the lift shaft.
- The traced nooks in the rubble. One uneven line at the heap's south foot replaces them.

## Unsure
- **Rubble in the west corridor (G-8).** Drawn closed, with pale walls behind it, by E-01 and F-03. The data's walker does get over it, up a slope just under 45 degrees. Somebody has to try it in the game.
- **Dome and round hole in the north hall (H-6).** The data has half the dome and nothing below the hole. The circle has no fill until an editor says what one sees there.
- **Gate _i9f at the lift (H-8).** Left open. That it shuts while the lift is away is a guess from its place.

## Checks
What `svgq finish` still reports, all looked at: the corridor behind the rubble as an island (meant), the two ledge ends at the foot of the stairs (the drop ends there), _i9f with no line (above), drops inside the rubble heap, and two pillar bases in the north hall.
''')
