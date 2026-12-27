import json
def i(id,who,box,text): return {"id":id,"for":who,"text":text,"applies_to":{"box":box}}
C,R,D="cartographer","reviewer","decorator"
h=[
i("lift-room-walls",[C,R],[225,209,287,239],"The round walls of the two lift rooms have no traced wall line, and no tracing setting tried gives one: they stand across an open shaft, far from the floor. The picture shows them as a thin circle with six pilasters. Centres in map units (240, 224) and (272, 224), radius about 14.3 (px: (960, 896) and (1088, 896), radius about 57). The corners in the picture come from the coarse 3D shape; the game map draws both as smooth circles, as F001 asks."),
i("lift-shafts",[C,D,R],[225,209,287,239],"Inside each circle only the ring round the lift, its straight walkway and the landing at the door are floor. The rest is an open shaft: the 3D view shows the round wall going on down past the walkway, and the round floor of map 9/13 lies about 16 yalms lower. The data has invisible collision there at -0.9 to 0.0 yalm with nothing drawn on it; the trim marks it notfloor, but walkable.geojson and floor-L0 still show it as floor: do not draw it as floor. The ring runs from radius about 3.4 to 5.1 map units (px: 13.5 to 20.5). The white disc inside it is where the lift platform stops, not a pit."),
i("high-ledges",[C,R],[224,208,288,308],"Every piece above level 0 is a wall cornice, moulding, pilaster top or wall top, 3 to 20 yalms up, not a walkway. The trim marks those of the lift rooms and halls notfloor. Five crumbs stay on level 1, 0.8 to 1.3 square yalms each, along the entrance corridor: the same kind, nothing to draw. The thin outer rings in floor-L0 are such ledges too. There is no upper floor to draw."),
i("floor-holes",[C,D,R],[226,258,286,270],"In the middle of each side room is a real hole in the floor, at (232, 264) and (280, 264), px (928, 1056) and (1120, 1056). The opening is a square of 1.5 map units (6 px), in a stone rim 2.3 map units (9 px) wide that stands 0.25 yalm over the floor: too low for a ledge of its own. Through it one sees the floor of a room of map 9/13, about 16 yalms below. The markers drop_p and drop_q stand there. The traced lines round the holes are only roughly placed: take these sizes."),
i("sheet-walls",[C,D,R],[240,240,272,250],"Three doorways have a plain brick wall across them on the side of the square hall: (241.5, 248), (264, 241.2) and (270.5, 248), px (966, 992), (1056, 965) and (1082, 992). From the other side, the stairs or the lift room, the 3D view shows at all three a full door frame about 3 map units (12 px) wide with that wall behind it; from the hall only wall is seen, with no frame. The three walls are copies of one mesh, el_kabe02. The walkable floor runs through all three, and the game map opens the west one. So they look like ways hidden from the hall, but neither that players pass them nor in which direction is proved here. The ordinary door _i98 at (248, 241.2) has a real door leaf."),
i("passages-in-brief",[C,D,R],[245,234,276,266],"Three passages to 9/13 listed in the brief at height 0, at px (988, 946), (1060, 946) and (1094, 1056), are not cuts: this map's own floor runs on through them, and map 9/13 has nothing there at that height (its highest point near here is 0.0, its floors lie at about -16). Draw plain floor, with no open end or fade. The true ways to other maps are the two lifts, the two holes and the two stairs."),
i("east-side-not-on-game-map",[C,R],[257,232,305,256],"The game map leaves out the stairs going east at v 245 to 251, the passage from the east lift room to the square hall below it at (264, 239), and that hall's east door. The data has them as walkable floor and the trim shows them. Both stairs go down from 0 to -16 yalms and are cut straight at u 208 and u 304 (px 832 and 1216), where the next map begins: open ends, not walls. The traced lines across the stairs there are no walls."),
i("corridor-end",[C,R,D],[268,308,289,356],"The entrance corridor is a stairway from v 308 on: it climbs from 0 to about 15 yalms and turns east at v 349 to 355, ending at u 288. The zone line to Beaucedine Glacier is at (272, 340), before the turn, and the game map ends the corridor there with an arrow. The turn is in the floor data and shows in the picture, but lies past the zone line. The corridor's walls have few traced lines below v 308: they stand straight at u 268.8 and u 275.2 (px 1075 and 1101)."),
i("removed-shapes",[R],[208,208,305,356],"Shapes of the game map that the trim removes: none. Only ceilings, the two domes, door lintels and the walls more than 3 yalms over the floor are cut."),
]
json.dump(h,open("out/handoff.json","w"),indent=2,ensure_ascii=False)
open("out/report.md","w").write("""# Pso'Xja, map 9/12: survey

## Trims
One trim, `halls`. The map has a single storey: two lift rooms, two square halls, a long hall with two side rooms, two stairs down and the entrance corridor. No real floor lies over other floor.

- One cut, 3 yalms over the floor, takes off ceilings and domes.
- Cover: 99.5% visible, passed. The wall lines are 38, as many and as long as before.

## This run
The regeneration ticket asks for the style guide of today. Most of that is drawing, for the later roles. In my files:

- `trim.json`, one change: the third operation (`notfloor` over the halls) now reaches up to 16.5 yalms instead of 14.5. Wall tops at 16 yalms had counted as floor, and so the lintel over the west doorway at (241.5, 248) was left standing on the picture. It is gone now.
- `handoff.json`: the sizes of the holes, their rims and the lift rings are measured. New are `sheet-walls` (three doorways with a wall across them) and `passages-in-brief` (three passages of the brief that are plain floor). The name Beaucedine is spelled right.

## Taken out of the floor count
- Cornices, mouldings, pilaster tops and wall tops, 3 to 20 yalms up.
- Invisible collision around the lift walkways. Nothing is drawn there: it is the open shaft. The cover lists it under "Floor no picture shows", with the dome ledges; both are left out on purpose.

## Remarks and findings
None were given to this role.

## Unsure
- Whether players can pass the three walled doorways, and from which side. The floor data runs through; the walls are drawn.
- Whether a player can step off the lift walkway onto the invisible collision. It is treated as shaft.
- The end of the corridor east of the zone line (v 349 to 355): kept, since the data has it as floor, but it lies past the exit.
- The round lift-room walls get no traced line. Settings tried in the last run and `reach_yalm` 4 with `cliff_drop_yalm` 0.5 in this one changed nothing useful. The handoff gives centres and radius.
""")
