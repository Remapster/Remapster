import json
H=[
("walkway-one-piece",["decorator","reviewer"],"The upper walkway (+6) is one floor-L1 piece from its north stairs to its south end. It holds the brief's pieces P9, P12, P13, P17, P22, P25 and P52. Its edge toward the street is solid. The walls below are dashed only at the arcade by (890,1328); elsewhere they lie within 1.5 to 3 yalm of the edge, and the room outlines show them.",[840,840,1200,1400]),
("walkway-stairs-open",["reviewer"],"The four stairs up to the walkway are plain floor between two side walls, open at the foot and at the top. svgq lint names some of these ends as loose; they are meant.",[840,840,1170,1400]),
("sunken-street",["decorator","reviewer"],"The middle of the street lies at -6 between the two ledges across it. The U of ledges north and south of it is the hole of a stair going down, open at its top. The stair passes under the landing (P10, P11) with dashed sides.",[870,980,1050,1260]),
("no-tone-steps",["reviewer"],"The street, the sunken middle and the walkway have the same tone: mg tone leaves one step at 15 yalm, more than the 6 yalm here. The ledges carry the difference.",[840,840,1200,1400]),
("room-sides-on-walls",["decorator","reviewer"],"Where the street side of a room lies on a drawn wall (rooms 454, 455, 458, 459, 464) the wall is that side and has the door's opening. The room outline ends on the wall, so no line is doubled.",None),
("chamber-pit",["decorator","reviewer"],"Room 464, the Chamber, stands in a deep pit with a ledge of floor round it. The band between the outline and the pit's edge has no floor. The game map fills the whole block gold, out to about the outer wall.",[981,808,1086,922]),
("gate-towers",["decorator","reviewer"],"The two closed shapes at the south gate are its solid towers. The strips of floor inside them, 150 and 64 yalm² in the brief's warnings, are left out: nobody can enter them. The crossbars of the gates are landmarks.",[713,1384,848,1516]),
("merchants-house-closed",["decorator","reviewer"],"Door _6t2 is walled shut and room 466 is left out, as remark merchants-house asks.",[880,1348,956,1408]),
("square-pillar",["decorator"],"The small closed shape at (1191,725) is the only spot without floor there. The game map draws a larger rounded block round it, and a small square at (1217,679) in the hall.",[1176,695,1218,742]),
("tenshodo-lines",["reviewer"],"Between the inn, the two passages, the hall and Aldo's Room each shared side is drawn once. The passages are open at both ends, where the room beside them has the door.",[1190,810,1306,1040]),
]
json.dump([dict(id=i,**{'for':f},text=t,**({'applies_to':{'box':b}} if b else {})) for i,f,t,b in H],open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Lower Jeuno, map 245/0, round r0

The drawing is new, made from the traced lines, the heights and the texture maps. The street runs at 30 degrees, and nearly every wall lies along it or square to it.

## Remarks

- **tenshodo-hall**: drawn. The inn (455), door _6tc, the passage with its stairs, door _6tf, then the hall (456).
- **aldos-room**: drawn. Door _6tg, the second passage, door _6th, then Aldo's Room (457).
- **kshama-counter-strip**: the strip is inside the outline of room 459. No counter is drawn.
- **merchants-house**: left out, and the wall is closed at door _6t2.
- **rolanberry-road**: the road ends square to its direction, between (688,1525) and (766,1571). compose fades it a little before that.

There are no open findings, so there are no replies.

## Moved or left out on purpose

- Walls are ruled straight. Pillar notches, planters, crates and the two small bays behind the walkway are left out.
- The upper walkway is one piece on the upper level, with solid edges.
- The ragged ledges at both ends of the sunken middle are ruled straight across the street.
- The two gate towers are closed shapes with no floor in them.
- The tower arcs and the fountain are landmarks, so they are left to the decorator.
- Nothing is drawn past the exit to the Residential Area.

## Unsure

- Room 464 is a plain rectangle; its real west side has two round bays.
- The walkway's back wall is one line. The real edge steps in and out by up to about 3.5 yalm.
- The brief's warnings ask for the floor inside the gate towers as `context`. I left it out, because it reads as a way through where there is none.
- Door _6td of the inn is drawn open, but the surveyor could not confirm that it opens.
""")
