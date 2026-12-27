import json
C="cartographer";R="reviewer"
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
h("walkway-parts-on-level-0",[C,R],"The walkways trim shows every raised walkway whole. The data counts their inner strips, which have nothing below, as level 0; the street trim leaves those out on purpose. Take each walkway's outline from the walkways trim, not from the levels.",[125,190,417,261]),
h("ramparts",[C,R],"West rampart, over the wall between the street and Westgate (floor about 6.3 to 7.9 yalm). The street trim shows the passages through the wall below it (floor -1.9) and leaves the solid wall between them empty. Walkways trim: the rampart from end to end. Its two ends join covered stairways (floor 6.3), which are in the street trim.",[213,277,238,303]),
h("ramparts-east",[C,R],"East rampart, over the wall between the street and Eastgate: the same as ramparts.",[338,277,363,303]),
h("ballistas",[C,R],"The dark wooden blocks on the ramparts are bases of ballistas, and crates. No floor of their own (F-05); the rampart runs on under them.",[215,280,361,300]),
h("transport-cages",[C,R],"Three wooden cages hang from cranes, each with a ramp. The doors _289, _28a and _28b are theirs. They are containers standing in the street, not rooms of a house; the street trim is cut open so that their floor shows. Their tops are marked as not floor.",[196,199,217,223]),
h("unreached-walkways",[C,R],"Raised walkways on both sides of the street (floor 2.9) that the data says nobody reaches. They are real wooden walkways with railings, like those people walk on. F-03: draw them, with paler lines. Walkways trim.",[357,214,376,255]),
h("unreached-walkway-south",[C,R],"The same: a raised walkway (floor 8.9 to 9.8) along the south houses that nobody reaches. Walkways trim.",[166,259,196,266]),
h("unreached-balcony-west",[C,R],"A house balcony (floor 8.9) that nobody reaches. The house itself still stands in the middle of it in the walkways trim.",[124,211,132,225]),
h("tavern-balcony",[C,R],"The balcony on the front of the tavern at the north-west side of Lion Square (floor 6.9). Nobody reaches it. The walkways trim shows it, with a ragged edge where the house front is cut.",[354,170,372,195]),
h("north-scenery",[C,R],"The square and castle parts north of the closed gate are no floor in the data and the game map does not draw them. The wall lines traced there are to be left out. The floor of this map ends with the way behind the gate (door _288), at about v 193.",[236,0,336,155]),
h("behind-the-gates",[C],"The curved tunnel outside Westgate is behind the closed door _283.",[164,304,204,328]),
h("behind-the-south-gate",[C],"The curved tunnel outside the south court is behind the closed door _282. The game map draws the Chocobo Stables beside it.",[260,355,293,382]),
h("wall-past-residential",[C,R],"The cover lists 87 square map units that no picture shows: the top of a wall (8.9) over the way past the residential exit, which nobody reaches. Left out on purpose (E-07).",[428,118,436,142]),
h("auction-house",[C,R],"The game map draws the South Auction House here. The data has only its two fronts, some pillars and no floor between them, so the trims leave it empty. Take the building's shape from the game map and from its fronts.",[254,295,322,325]),
h("stalls",[C,R],"The tents and canopies (two in Victory Square, one in each street beside it) are cut away in the street trim, as they hide floor. The square wall lines there are what is left of them. The walkways trim still shows them whole.",[222,262,354,284]),
h("roofs-and-trees",[R],"Removed in the street trim: roofs, upper house fronts, arches over the street, tree crowns and the top of the monument in Lion Square (its base stays). All of them stand over floor or beside it.",[60,164,420,366]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 80/0, Southern San d'Oria [S], round r0

## Trims

- **street**: streets, squares, gates, tunnels and the passages through the walls. Everything more than 3 yalms over the floor is cut; a lower cut opens the three transport cages.
- **walkways**: the raised walkways along the houses, the bridges and covered ways between them, and the two ramparts. Cut 2.5 yalms over them. A fixed cut opens the walkways west of Squire Alley, and the tavern's balcony is kept.

The data counts parts of the walkways and ramparts as level 0. They are excluded from street and are targets of walkways, so that each reads as one.

Not floor: the tops of the three hanging cages, and the ballista bases and crates on the ramparts.

## Cover

Passed. Street 99.8%, walkways 100%, all floor 99.8%. One patch no picture shows: a wall top past the residential exit, left out on purpose.

## Remarks and findings

There were none.

## Unsure

- Unreached walkways (three places and the tavern's balcony): I show them, to be drawn with paler lines (F-03). An editor may want them left out.
- The transport cages: I count their inside as floor, since they have doors; they could also be taken for crates.
- The South Auction House has no floor in the data; its shape has to come from the game map.
- The closed gates: the tunnels at Westgate and the south court are still in the street trim. On an alternate E-11 would leave them out, but nothing here says this map is one.
""")
