import json
D,R='decorator','reviewer'
H=[
('stairs',[D],'Three stair pairs, each round a corner, left as plain floor: 16 down to 8 yalm at x 627-653, y 836-884 and x 653-696, y 883-909; 8 down to 0 at x 968-1011, y 883-909 and x 1011-1037, y 909-960; 8 down to 0 at x 840-883, y 1011-1037 and x 883-909, y 1037-1080. This box covers all three.',[627,836,1037,1080],0),
('chamber-steps',[D],'A few low steps, 8 down to 7 yalm, lead from the chamber into the side chamber with the shaft.',[786,1139,806,1165],0),
('rubble-north',[D,R],'Rubble 2 to 4 yalm high blocks the corridor here; it is not drawn as a wall. Without a mark for it the corridor looks walkable. Past y 764 the walls are paler on purpose: nobody gets there. The end at x 928 is open because the data stops there.',[883,745,909,781],0),
('rubble-northeast',[D,R],'Rubble blocks the corridor here, as in the north; past y 890 the walls are paler on purpose. The game map does not draw this corridor. The end at x 1184 is open because the data stops there.',[1139,870,1165,905],0),
('rubble-southeast',[D,R],'Rubble blocks the corridor here, as in the north; past y 1290 the walls are paler on purpose. The game map does not draw this corridor. The end at x 1120 is open because the data stops there.',[1139,1272,1165,1305],0),
('closed-south-door',[D,R],'A closed double door stands here, seen in 3D, that is not among the listed doors, so the chamber wall goes on across it. The short floor behind is out of reach, has paler walls and ends open at the edge of the data.',[755,1184,781,1217],1),
('ladder-shaft',[D,R],'A shaft with a railing and a ladder on its east side, about 20 yalm deep. It is marked as a pit: no walkable floor of any map of the zone was found at its foot. The game map does not show it.',[819,1146,833,1158],0),
('hall-partitions',[D,R],'The lines inside the six halls are real walls up to the ceiling, which the game map leaves out. Each is about 1 yalm thick and drawn as one line along its middle; the 2.5 yalm posts at their ends and corners are left out. The free ends and the gaps of 28 px are right: the gaps are the 18 doors.',[964,964,1340,1212],0),
('no-rooms',[R],'brief.md lists six pieces of floor behind doors, to be drawn as rooms. They are only the strips of floor under the partitions: the middle of each partition lies in them, and the floor on both sides of it belongs to the main floor. So interiors is empty on purpose and the halls are floor with walls.',[964,964,1340,1212],0),
('thick-walls',[R],'The walls between the halls are 8 px thick in the data and drawn with both faces, where the game map has one line.',[1084,964,1220,1212],0),
('coast-arrow',[D],'The arrow and label to Misareaux Coast start out pointing north from the zone line, but the way turns west at y 768 and the game map points west there. They fit better at the west end, about (550,768).',[540,640,660,816],0),
]
json.dump([{**{'id':i,'for':f,'text':t,'applies_to':{'box':b}},**({'meant':True} if m else {})} for i,f,t,b,m in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Sacrarium, map 28/1, round r0

There were no remarks and no findings. The whole floorplan is new.

## What is drawn

- The corridors, the chamber and the six halls, all with built walls on the traced positions. Pilasters and small nooks are left out.
- The walls beside the three stair pairs, which the traced lines lacked, joined straight on.
- The partitions of the six halls, one line each along the middle, with a gap at each of the 18 doors. The game map shows only the square halls.
- The doorways into the halls and the door _0s0 at their true width, narrower than the corridors.
- The ways on: to Misareaux Coast as far as the game map draws it, and two short pieces to map 28/2. All three are set to solid sides, as on the game map.
- The ladder shaft, as a pit.
- Four pieces of floor nobody reaches, with paler walls: behind the three rubble heaps and behind the closed south door.

## Done on purpose

- No rooms. The six pieces that brief.md calls floor behind a door are the strips under the partitions, checked against walkable.geojson. The inside of each hall is main floor.
- The chamber's stepped corners are cut at 45 degrees, as on the game map. Its north wall lies 2 px further north than traced, so that wall and door are one line.
- The posts of the partitions are left out.
- Rubble has no line; the decorator is told where it lies. The drops that `svgq.py finish` still lists are on the rubble.
- The free ends that lint lists are the partitions' ends and the places where the data stops.
- lint's gaps of 5 px are the jambs of the narrow doorways.

## Unsure

- The shaft: pit or hole. The 3D view shows no floor at its foot, but the ladder could lead on by a script.
- The rubble corridors in the northeast and southeast and the floor behind the south door are missing on the game map. They follow rule F-03; a remark can leave them out.
- Whether the partitions, at the full width of a wall, are too strong beside the plain halls of the game map.
''')
