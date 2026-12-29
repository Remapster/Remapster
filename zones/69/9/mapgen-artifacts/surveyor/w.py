import json
C=["cartographer","reviewer"]
H=[
("ice-pillar",C,"The white cone is a pillar of ice from the floor to the ceiling. People walk round it. The brief lists its flank as piece P2, a bridge that crosses the floor: it is none, so draw no bar in floor-L1 and no line for it in walls-hidden. The game map does not draw the pillar.",[317,286,324,293]),
("rock-pillar",C,"The white hole in the floor is the core of a rock pillar, with no floor inside. The wall preview has no line round it, and the game map does not draw it.",[307,288,311,292]),
("frozen-pool",["cartographer","decorator","reviewer"],"The pale blue sheet with a dark grid is ice, a frozen pool people walk on. It is floor, not water. The paler blue patches elsewhere are frost on the floor.",[324,282,333,294]),
("ice-doorways",C,"The bright white pieces across the tunnels are doorways of ice, ten in all, cut 3 yalms over the floor. They are openings with floor running through, the small level 1 pieces on them are the ice itself and no bridges. Their flared ends stick out past the tunnel walls: do not follow them as walls.",None),
("open-ends",C,"Six ends of the floor are cuts in the data where the way goes on to another map, seen in the whole zone: west at (200,264) and (200,296), north at (272,256) and (304,271), east at (344,280), south at (320,304). The wall preview puts a line across all or part of the ends at (200,264), (304,271) and (320,304): leave those open. The game map closes all of these ends with a wall.",None),
("dead-ends",C,"The three thin tunnels in the north, ending at (192,215), (208,216) and (256,215), are real dead ends in rock, closed on the game map too. No way goes on there in the whole zone.",None),
("wall-gap",["cartographer"],"The wall preview leaves a gap in the south wall of this chamber, about x 260 to 266 at y 268. The wall is whole there in the picture.",[259,266,268,270]),
("removed-shapes",["reviewer"],"The trim removes only the rock ceiling, hanging icicles and the tops of the doorways and pillars. It removes no shape the game map draws.",None)]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":{"box":b}} if b else {})) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Survey of 69/9, Leujaoam Sanctum, round r0

## Trims

One trim, `tunnels`. The map has one storey, and no way crosses over another.

- `cut` at 3 yalms over the floor: takes away the rock ceiling, hanging icicles and the tops of the ice doorways.
- `notfloor` on 0:577: the flank of the ice pillar in the east chamber. The brief lists it as a bridge (P2). It is a cone of ice up to the ceiling. It stays in the picture.

The cover passes: 98.8 % of the floor shows. What stays hidden is small: strips under the ice doorways and along rock edges, and the foot of the pillar. "Floor no picture shows" lists only the pillar, marked as not floor.

## Remarks and findings

None this round.

## Unsure

- Whether the ice pillar and the rock pillar west of it are to be drawn. The game map shows neither.
- The game map closes the six passages with walls. The data and the whole zone show ways going on there, so the handoff asks for openings.
- The doorways may be shut by ice in some states of the assault. The data here shows them open.
""")
