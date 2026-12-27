import json
C="cartographer";V="reviewer"
h=[
("closed-ways",[C,V],"The preview gives almost no wall lines along the floor the data's walk does not reach; the trim picture and heightmap do show it. The game map draws it all, so trace its walls by hand from the picture: the north arm to Kamihr Drifts, the north cross way and north shaft, the east arm to Yorcia Weald, the west chamber with its way, and the ends of the ways to Cirdas Caverns, Marjami Ravine and in the south-east.",None),
("closed-or-one-way",[C,V],"Not settled: whether these ways count as unreached (F-03, paler lines). The north and east arms hold the exits z7l8 and z7l2, so people coming in from those zones most likely walk them. They end about 7 to 10 yalm above the middle hall, on ledges at (298-310, 218-222) and (298-310, 226-230). The data shows the drop, not whether people jump down it.",[284,205,320,236]),
("hall-ledges",[C],"The middle hall lies at -20. The mouths of the north and east arms lie over its north and south edge at about -13 to -10. Draw a ledge there, not one open floor.",[296,216,312,231]),
("box-edges",[C],"Straight edges and thin dark lines across a tunnel are where two cuts of the trim meet, no walls: at x 298.5 (y 217-234), x 157.3 (y 231-237), y 237 (x 141-146), y 140 (x 268-275), y 172 (x 300-307) and a few more in the closed ways. The wall goes on naturally there.",None),
("stray-lines",[C],"Traced lines that are no walls of a walkway: the short stroke at (285-289, 165-171), a drop where the north arm meets the cross way; those at (258-261, 153), rock and ice past the shaft's end; and at (112-118, 252-259), fallen rock in the west chamber. The traced lines also close reached floor at (313, 296), (222, 321) and (240, 344), where the picture shows floor going on.",None),
("no-bridges",[C,V],"The level 1 pieces P2 and P3 of the brief are no bridges: they are roots and the outside of the rock wall at the two gates. They are marked notfloor. Draw no floor-L1 for them.",[257,229,269,299]),
("pit",[C,V],"The round dark shape is a rock shaft with its bottom at -50, beside a tunnel at about -30. It has no walkable floor in the data. The game map draws a green disc there. The trim keeps it.",[295,337,326,367]),
("shaft-pool",[C,V],"The north shaft ends in a small ice cave with a pool at about (253, 148); the game map has a small green dot there.",[249,144,262,156]),
("roofs-removed",[V],"The trim removes only the rock roofs and the roots on them. The game map draws none of those.",None)]
o=[]
for i,f,t,b in h:
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    o.append(d)
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of Woh Gates, 273/1, r0

## The trim

One trim, `tunnels`, shows the whole map. Cover passes: 99.9% of the reached floor is visible, and 92% of the floor the data's walk does not reach. No patch of 20 square map units or more stays hidden.

- **Reached tunnels**: 12 boxed cuts, 3 yalm over the floor.
- **Closed ways**: 42 boxed cuts at fixed heights. A cut measured from the floor counts reached floor only, and one cut over the whole map took these ways away. The game map draws them, so they stay (F-03, F-06). Their floors run from -50 to +43 yalm, so the cuts go down them in steps.
- **Not floor**: 2 boxes at the two gates, on roots and the outside of the rock wall. The brief lists them as pieces P2 and P3 over other floor.

This is many operations. Fewer would cut floor open or leave roofs standing on the slopes.

## Wall lines

Default settings. The reached tunnels trace cleanly. The closed ways get almost no lines, and the cartographer has to draw them from the picture (`closed-ways`).

## Remarks and findings

There were none.

## Unsure

- Whether the north and east arms count as unreached. They hold the exits to Kamihr Drifts and Yorcia Weald and end on ledges over the middle hall, so people may come in that way and drop down (`closed-or-one-way`).
- The mouth of the east arm has a straight west edge at x 298.5. Up to about 2 map units of sloping ground may be missing there.
- The pit in the south-east: the game map marks it green, and the data has no floor in it (`pit`).
""")
