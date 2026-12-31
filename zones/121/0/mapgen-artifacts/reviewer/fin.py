import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The four hollows of hollows-with-water are ponds now, green right up to their lines, with the ways past them open, and nothing of the earlier work got lost. Two things differ from the style guide, both for the cartographer: three small pools that fill narrow ways are drawn as plain floor, and the low, narrow shelves in the northern arm have lines of their own."
d['remarks']={"cartographer:hollows-with-water":"followed: wall-4 to wall-7 have no pit mark and keep their place, pond-1 to pond-4 fill them with rm-f-pond up to the line, no floor lies inside, the ways past are open, and the ground under the trunk in E-8 is floor"}
d['new']=[
{"role":"cartographer","cell":"F-8/a1","box":[708,969,722,980],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"Three small pools in the narrow ways are drawn as dry floor",
"text":"The brief lists deep water in the hollows at (714, 975), (882, 1163) and (1007, 1355), about 1.1 to 1.2 yalms under the ground beside them, and the map shows plain floor there. W-12 asks that each hollow of that table is a pond, so this answers the question in the handoff small-pools; hollows-with-water names only the four large ones and does not say that these stay dry. The worry that an edge makes the way look shut is met by S-04: where players walk through water, the shore is a much lighter line. Take the water's area out of floor-1 from wall to wall: about y 971 to 978 in F-8, x 878 to 885 in G-9, x 1003 to 1010 in H-11. Leave the walls on both sides as they are, and draw each of the two shores across the way as a short piece of rm-s-water_edge with data-landing=\"1\". Ask the decorator in your handoff to fill each with rm-f-pond (S-03), with no edge of its own. The pool in H-11 lies behind tree-15 and will show only in part; the tree stays. stops.geojson has no wall or drop at the three pools, so the ways stay open. Also in: G-9, H-11."},
{"role":"cartographer","cell":"F-5/c3","box":[724,570,811,780],"ids":["ledge-1","ledge-2"],"severity":"medium","category":"design",
"title":"The narrow shelves in the northern arm have lines of their own",
"text":"ledge-1 and ledge-2 run beside the outer walls for their whole length, so the arm to Ro'Maeve seems to have double walls. W-05 (2026-12-30) says that a shelf up to about 2 yalms high that runs along the foot of a wall and is no more than 10 px wide has no line of its own. These are such shelves: the brief's barriers give steps of 1.8 to 2.3 yalms, and the floor on them is about 5.5 px wide on average, at its widest 9.6 px in the east and 10.7 px at one spot in the west, near (764, 624). The game map draws only the outer line too. Take out ledge-1 and ledge-2 and leave the floor as it is, out to the outer walls. Earlier reviews accepted both lines for their height alone; this takes that back. ledge-3 at Dragon's Aery stays: it lies across a way. Also in: F-4, F-6."}]
d['coverage']['F-5']="ledge-1 and ledge-2 follow shelves too low and narrow for a line, a finding; crystal-1 small but clear"
d['coverage']['F-6']="the way south beside tree-2 is open; ledge-2 runs on into this cell, see the finding in F-5; crystal-2 leaves room"
d['coverage']['F-8']="junction and glade open, crystals 4 and 5 leave floor; the small pool at (714, 975) is missing, a finding"
d['coverage']['G-9']="both ways to the Outpost open, trunks 13 and 14 at the walls; the small pool at (882, 1163) is missing, see the finding in F-8"
d['coverage']['H-11']="trees 15 and 16 stand before the narrow way, which shows on both sides of each; southern way open; the small pool at (1007, 1355) is missing, see the finding in F-8"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a,b=r.index('## Routes'),r.index('## Not sure of')
routes=r[a:b]
for x,y in [("Walked again: the way beside tree-2 is open now (F014).","Open beside tree-2. The two inner lines in the northern arm look like a second pair of walls: raised. The small pool at (714, 975) is not drawn: raised."),
("the pit at (653, 1039)","the pond at (653, 1039)"),("the pit at (912, 1036)","the pond at (912, 1036)"),("the pit at (908, 1262)","the pond at (908, 1262)"),
("F-9, G-9. Open.","F-9, G-9. Open; the small pool at (882, 1163) is not drawn: raised."),
("Walked again: a red arrow","A red arrow"),(" and no brown arrow (F015)"," and no brown arrow"),
("so it was not raised.","so that was not raised. The small pool at (1007, 1355), behind tree-15, is not drawn: raised with the other two.")]:
    assert x in routes,x
    routes=routes.replace(x,y)
open('out/report.md','w').write("""# Review r0 of The Sanctuary of Zi'Tah, map 121/0

All 46 drawn cells were looked at and all routes walked. The four hollows of hollows-with-water are ponds now, and the ways past them are open. There are two new findings, both medium and for the cartographer: three small pools drawn as dry floor, and lines along narrow shelves in the northern arm.

"""+routes+"""## Not sure of

- The three small pools: hollows-with-water names only the four large hollows, and the cartographer asks the editors about these. W-12 wants every hollow of the brief's table to be a pond, so they were raised. An editor may still prefer plain floor. That people can wade through comes from the data; nobody has tried it in the game.
- The shelves in the northern arm: the rule says up to about 2 yalms high. The steps are 1.8 to 2.3 yalms in the brief, but the top of a shelf rises to nearly 3 yalms at the wall in places. One spot is 10.7 px wide against the 10 px of the rule.
- The ticket of the last run wanted crystals in place of the bare trunks; the remark giant-trees keeps the 40 trunks. Both are there.
- Trees 15 to 17 cover parts of the narrow way behind them. Clearing it needs smaller trees or a longer move than the remark allows.
- crystal-1 is about 7 px high and looks like a speck at normal size.
- Dragon's Aery: that people only arrive there, and only drop down from the bank, comes from the data. Nobody has tried it in the game.

## Tool messages that are no fault

- reach calls the exit to Dragon's Aery cut off, which is right because of the drop. The island in H-9 is the guard house.
- lint: the loose end at (746, 780) is the end of ledge-2, which goes if the finding is followed.
- decor-check: 19 trunks lie on walls. They stand at the wall as on the game map, and none closes a way.
- drops lists 432 spots with no line. The tallest are the high ground beside the exits to Dragon's Aery and Meriphataud Mountains; the others were not checked one by one.
""")
