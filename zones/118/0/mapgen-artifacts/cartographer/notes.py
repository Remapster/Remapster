import json
json.dump([{"id":"F010","reply":"fixed","text":"wall-2 now runs on from (755, 734) to (760, 731) and ends on the end of wall-17, the west corner of the mouth. The west side and floor of the covered way were cut back to that corner, from (762, 735), so nothing sticks out into the floor. The mouth stays open, about 9 px wide, and reach still finds the exit.","changed":["wall-2","wall-17","floor-16","floor-1"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='shakrami-way':
        e['text']="The way to the Maze of Shakrami is a cave under mountains, drawn as a covered way from its mouth between (760, 731) and (769, 728) to the exit at (736, 708). The cliff lines end at the two corners of the mouth. The game map does not draw it."
h.append({"id":"coast-ends","for":["decorator","reviewer"],"text":"The drawn coast ends where the game map's land ends: in the north at about (1286, 522), in the southwest at (609, 1356). Past these two points no line stands between the land and a sea that goes on to the edge of the map. In the north the data has the coast go on, near x 1295 from y 524 up to y 448, where the data ends; the game map leaves it out, and so does the drawing. In the southwest the data ends at x 608."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Buburimu Peninsula (118/0), round r0

A run for a regeneration ticket about the names of the waters and the sea. One finding was open for me; there was no feedback.

## What I did
- F010, fixed: the cliff line `wall-2` runs on to the west corner of the cave mouth to the Maze of Shakrami, at (760, 731). The west side and the floor of the covered way now end at that corner too. The mouth is open.
- The ticket: names and water are the decorator's, so I changed nothing for it. I compared the two ends of the coast with the data and the game map; see "Unsure".
- Everything else in the drawing is as it was, F003, F004 and F005 too.

## Left as they are
- The loose ends `lint` names are the short bank lines and the open ends of the beach cliffs. The islands `reach` names are the outer lands, the rocks and the outpost. All five exits are reachable.
- `finish` also lists 1006 drops beside walked floor with no line, the tallest 11.1 yalm. I did not go through them this round.

## Unsure
- The coast ends at about (1286, 522) in the north and (609, 1356) in the southwest, as the game map's land does. A sea that goes on to the edge of the map has no coast line past these points. In the north the data has about 75 px more coast, up to y 448. I left it out, as the game map does; it can be added if the sea needs it.
- The shore is drawn where the sand ends, 9 to 12 px past the walkable floor, and has a line across the open beaches. The game map only fades there.
- The floor past the exits to Bibiki Bay and the Labyrinth of Onzozo hardly shows.
- The short bank lines on the plain are very small and may read as specks.
''')
