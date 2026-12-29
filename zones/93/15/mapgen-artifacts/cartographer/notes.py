import json
b=lambda *a:{"box":list(a)}
R=["reviewer"];DR=["decorator","reviewer"]
json.dump([
{"id":"hollow-water","for":DR,"text":"The hollow in the west of the cave is a real drop of 5 to 8 yalms. The game map tints it green and the data flags water there, but the 3D views show bare dark rock. It is drawn as the game map has it: its floor is left out and lines close it all round, for the decorator to fill as a pond. If it is judged to be dry, it is a pit instead: one closed line with data-pit.","applies_to":b(860,992,892,1052)},
{"id":"hollow-west-end","for":DR,"text":"The hollow's west side is closed by a line across the cleft at x 862. The cleft falls to 2 yalms, nobody reaches it and the game map leaves it out, so nothing is drawn west of the line.","applies_to":b(800,996,872,1048)},
{"id":"open-passages","for":DR,"text":"The four tunnel ends are open and run on 30 to 40 px, although the game map draws them round and closed: the brief lists passages there to maps 3 and 18. The ways past them follow the zone's own tunnels. Doors of fallen rock lie across them, and whether these open in play is not known. All four are marked as not covered (F002): only the cave itself lies over them, and maps 3 and 18 draw the same tunnels with solid sides.","applies_to":b(1020,910,1140,1318)},
{"id":"left-out","for":R,"text":"Left out on purpose: the ledges and the hole high in the north-west rock face, which look out of reach though the data counts them as walked floor.","applies_to":b(860,980,880,1016)},
{"id":"boulder","for":DR,"text":"The traced closed line here is a boulder on the cave floor, not a wall; it is left out and the floor runs on under it.","applies_to":b(888,1024,908,1040)}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Ruhotz Silvermines, map 93/15, round r1

There were no remarks. F002 is fixed: the ways past the four passages had dashed sides and now have solid ones.

## Drawn
- The tunnels and the cave as one natural floor with natural walls, from the traced lines, with fewer points.
- The hollow in the west of the cave, with a ledge along its rim.
- The four passages (three to map 3, one to map 18), open, each with a short way past it that follows the zone's own tunnels.

## Moved or left out on purpose
- Left out: the cleft west of the hollow, the ledges high in the north-west rock face, the boulder on the cave floor and the roof timbers.
- The wall behind the hollow is drawn by hand from the texture map, and a line closes it at the cleft.
- All four ways past the passages are marked as not covered, so their sides are solid and fade out, as on maps 3 and 18 (F002).

## Unsure
- `hollow-water`: the game map and the data's flag say water, the 3D views show dry rock. It is left for the decorator to fill as a pond; if dry, it should be a pit.
- `open-passages`: the game map draws the four ends closed, and doors of fallen rock lie across them. Whether they open in play is not known.
- `left-out`: the data counts the north-west ledges as walked floor. They look out of reach.
""")
