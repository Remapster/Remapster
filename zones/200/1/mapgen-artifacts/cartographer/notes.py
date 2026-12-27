import json
L=[("holes",["decorator","reviewer"],"The brown shapes in the corridors are 20 holes in the paving, marked data-hole: floor of map 200/16 lies about 12 yalm below. The game map does not draw them. Some were drawn up to about 2 px smaller so that the narrow way between them stays visible. They need no arrow.",[920,984,1144,1128]),
("cell-ways",["decorator","reviewer"],"Two holes close the corridors at (928, 1056) and (1056, 1056) from side to side; the way round goes through the cells on the outer side. That is why the four doorways from cell to cell are drawn, although the game map leaves them out: (960, 1034), (1024, 1078), (906, 1056), (1078, 1056). The doorways are cut about 7 to 8 px wide in the lines, so that about their true 5 px stays open between the inked ends.",[896,1024,1088,1088]),
("hole-doorways",["reviewer"],"The holes at (989, 1040) and (992, 1070) lie right at doorways of cells, so their outline runs close to or into the opening. That is so in the data.",[984,1034,1000,1078]),
("broken-stairs",["decorator","reviewer","surveyor"],"ledge-1 at y 941 is where the flight has collapsed: about 1.7 yalm down, from north to south. The game map does not show it. A rubble block about 1 yalm high at the west wall, (1051, 943), may let people climb back up; the pictures do not settle it. So a one-way arrow here needs a check in the game first.",[1048,934,1064,952]),
("passage-16",["decorator","reviewer"],"The low corridor (height -6) leads on south to 200/16 under the upper corridor. The data ends at y 896; the faded floor starts at y 886, 10 px early, because the preview fades a way only from 32 px of length and with no other floor on it. The two corridors do not join, although the game map lets them run together.",[920,880,936,924]),
("north-bend",["decorator","reviewer"],"The bend to the west in the entrance corridor is real floor. The game map leaves it out and puts its arrow there; the exit is at the north end, (864, 768).",[844,764,872,832]),
("gate",["decorator","reviewer"],"The east wall of the hall is open at the gate _5k0, the passage to 200/2, although the game map draws it closed.",[1144,1108,1184,1132]),
("wall-thickness",["reviewer"],"The thin walls between corridor and cells, and between the cells, are one line each, as on the game map; in the data they are 2 to 4 px thick.",[896,1024,1088,1088]),
("stairs",["decorator"],"Stairs left as plain floor, boxes in px: 858-870 x 845-882; 903-920 x 922-934; 922-934 x 935-954; 974-1011 x 858-870; 1050-1062 x 903-921; 1062-1082 x 922-934; and the upper rest of the broken flight, 1050-1062 x 935-941.",[856,845,1084,956])]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in L],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Garlaige Citadel, map 200/1, round r0

There was no feedback and no finding. The whole map is drawn: the entrance way, the corridors, the twelve cells, the east hall, the exit and the two ways to other maps.

## How it is drawn
- All ground is laid stone, so the walls are built and straight. The pilasters are left out as small nooks. The gaps in the traced lines at stairs, pilasters and holes are closed along the floor's edge.
- The seven bricked-up corridors end at a wall.
- The walls of the cells are one line each. The doorways are drawn, also the four from cell to cell that the game map leaves out.

## Different from the game map, on purpose
- 20 holes in the corridor floors. I looked below at 13 spots, at least one in each group of holes, and saw cave floor every time; at the four spots checked map by map it belongs to 200/16.
- A ledge across the broken stairs at (1056, 941), about 1.7 yalm high.
- The bend in the entrance corridor, the open gate in the east, and the corridor to 200/16 that does not join the upper one.

## Moved on purpose
- The faded floor to 200/16 starts 10 px before the data ends, so that the preview fades it.
- Some holes are up to about 2 px smaller than in the data. Doorways are cut wider than measured, as the ink takes about 3 px.

## Unsure
- Whether people can climb back up at the broken stairs, over the rubble at the west wall.
- Whether the small holes read as holes at normal size, above all the groups of three.
- `svgq.py reach` names narrow ways beside two groups of holes, at (950, 997) and (1078, 997). In the data the way there is about 1 yalm wide.
""")
