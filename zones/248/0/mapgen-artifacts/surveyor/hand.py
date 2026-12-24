import json
C="cartographer";R="reviewer"
H=[
("guild-roofs",[C,R],"The flat roofs of the two guild houses are real floor, height 11.7. A stair on the north side of each house (6.6 to 11.9) leads up from the street, and a footbridge joins the roofs. The trim roofs shows them. They lie over the shop rooms and, at the south ends, over the street.",[238,273,274,302]),
("footbridge",[C,R],"The game map draws the footbridge between the guild houses. The street trim removes it, because the street runs under it at 6.5 to 7.1; the roofs trim shows it.",[250,280,262,284]),
("house-ends",[C,R],"The game map draws round ends on the four houses. They hang over the street or its bank, so the street trim cuts them off and the houses look square there. Take the outlines from the roofs trim, where nothing is removed.",[196,260,310,306]),
("closed-roofs",[C,R],"The roofs of the inn and the Mayor's Residence are marked as not floor: I found no stair or ramp to them. The brief lists them as floor behind doors _6w3 and _6w0; that is the roof above the door, not a yard or back passage.",[196,260,310,306]),
("inn-north-wing",[C,R],"The north wing of the inn is closed: floor at 15.1 that no path reaches, outside room 482. In the street trim its west part is cut away in a curve. That curve is no wall; the true outline is in the roofs trim.",[284,260,310,274]),
("hills",[C,R],"The grass hills and terraces round the town and gate road are marked as not floor. Their ground stays in the pictures. The preview gives a line at the foot of the cliffs only; the game map also draws a second line higher up, along the top of the cliffs. That one has to come from the picture.",[184,110,321,342]),
("seam-lines",[C],"Straight stray lines in the street trim's wall lines, at about y 288, y 320 and x 288, cross streets, stairs and hill. They stand on no wall and look like the seams between ground tiles.",[222,286,321,322]),
("quay-edge",[C],"The preview of the street trim has no line along most of the harbour's edge; the lines of the roofs trim have it. Take it from there.",[206,304,294,332]),
("pier-end",[C,R],"The pier's planks end at y 335.6, about where the game map ends it. The data has floor on to y 345.5 with nothing drawn over it: the way onto the ferry. No trim can show it.",[268,328,272,346]),
("ferry",[C,R],"The box in the water west of the pier is the cabin of the ferry (sub area 485). It is scenery, not a room. The game map does not draw it. The rowboat at 244,316 is on the game map and stays.",[253,337,269,351]),
("huts",[C,R],"The gatehouse, the shed east of the guild houses and the Sea Travel Agency have no room of their own. The street trim cuts their roofs; the game map draws all three filled, with whole outlines in the roofs trim. The agency's roof is marked as not floor.",[273,217,287,318])]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Selbina, map 248/0: surveyor, round r0

Two trims. The cover passes: `street` 99.8%, `roofs` 100%, all floor 99.8%. Every room shows at 99% or more.

## The trims

- **street**: streets, quays, pier and the rooms of the four houses. Everything more than 3 yalms over the floor is cut, except the ground itself. Three more cuts at a fixed height clear roof the first one left over the rooms. Palms are dropped.
- **roofs**: nothing removed. It shows the flat roofs of the two guild houses, the stairs up to them and the footbridge between them. They lie over rooms and street, so they need a trim of their own. It also shows the whole outline of every building.

## Left out as no floor

- The grass hills and terraces round the town and along the gate road. The ground stays in the picture.
- The roofs of the inn, the Mayor's Residence and the Sea Travel Agency, and four porch roofs.
- The ferry's cabin at the pier, as scenery.

## Remarks and findings

None this round.

## Unsure

- **Hills.** The data counts them as reached, about 8,900 square map units, more than the town itself. I judged them out of reach from the cliffs round the streets and from the game map, which draws only the ground between them. I did not trace how the data gets up there. If players can walk there, the `notfloor` hill boxes must go.
- **Inn and Mayor's roofs.** I found no way up. The data counts them as reached, I think because the doors lie under them.
- **Inn, north wing.** The cut takes part of its closed floor in a curve. No reached floor is lost.
- **Pier end.** About 25 square map units of floor past the planks have nothing drawn over them, so no trim shows them.
""")
