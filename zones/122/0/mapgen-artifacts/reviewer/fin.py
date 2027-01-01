import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket's three drawing faults are mended: the covered ways end at the halls' mouths, no dash shows beside the gate's arch, and the south edge of the land runs out to both sides. Every way people walk is open and the map reads well. What is left are the shadows on the halls' walks, which are for compose, and two small blemishes: floor corners that miss their wall, and a pale line cut off square."
d['remarks']={
 "cartographer:ticket-2026-12-31":"followed: F001 and F003 are mended in the west and the east. F004 was looked at as asked: the shadows are still wrong, so it stays open for compose.",
 "decorator:ticket-2026-12-31":"followed: F002 is mended, the arch's sides run straight up at x 1012 and 1036 and no dash shows beside them."}
d['new']=[
 dict(role='cartographer',cell='H-10/b3',box=[990,1280,1000,1305],ids=['floor-190','floor-241','floor-187','floor-238','floor-186','floor-237'],severity='low',category='correctness',
  title="Six floors cut a corner of their edge",
  text="Each of these floors leaves out one point of the line beside it, so a thin wedge of the wrong colour shows at zoom 2 and closer. The floor's edge runs exactly along the line (W-01). Paper shows on the floor's side: floor-190 goes straight from 991,1303 to 998,1282, but wall-296 has its corner at 998,1299; floor-241 from 1050,1282 to 1057,1303, but wall-303 has its corner at 1050,1299; floor-187 goes from 597,1262 to 627,1265, but the pool's edge wall-t4c519 ends at 625,1270; floor-238 from 1421,1265 to 1451,1262, but wall-t27126 ends at 1423,1270. Floor shows outside the wall: floor-186 goes straight from 758,818 to 796,802, but wall-204 has its corner at 762,812; floor-237 from 1252,802 to 1290,818, but wall-255 has its corner at 1286,812. Right is: put the missing corner into each floor (998,1299 and 1050,1299; 762,812 and 1286,812), and move the points 627,1265 and 1421,1265 to 625,1270 and 1423,1270. No wall moves. Also in: E-10, K-10, F-6, J-6."),
 dict(role='compose',cell='F-6/c1',box=[764,718,784,732],ids=['wall-318','wall-327'],severity='low',category='design',
  title="The free end of the second terrace line is cut off square",
  text="wall-318 ends in the open at 770,725 and is cut off square at full width. A line that ends in the open tapers to a point (W-10). The new south edge, wall-333 and wall-334, has the same class and mark and does taper at its free end, so it is not the pale kind of line as such. The line stops there on the game map too, so its place is right; only the taper is missing. Also in: J-6, at the end of wall-327 at 1278,725."),
]
d['changes']=[
 dict(id='F001',status='fixed',why="wall-86 and floor-77 end at the mouth, on the line between the hall's two wall ends at 315,919 and 295,909; in the east wall-178 and floor-169 end at 1733,919 and 1753,909. No loose dash and no paper wedge is left on either hall's floor."),
 dict(id='F002',status='fixed',why="The sides of gate-arch run straight at x 1012 and 1036 from y 596 to 562, and at zoom 8 no dash shows beside or inside them."),
 dict(id='F003',status='fixed',why="wall-333 and wall-334 carry the south edge at y 1452 from the rim's corners out to x 84 and x 1960. They join without a gap, are pale like the rest and taper where the game map's line fades."),
 dict(id='F004',status='open',why="Still so in the finished map of this run. Soft dark patches lie on the flat walks at 295,1070 (the strongest, on to about 283,1095), at 547,773, near 145,1060 and near 98,1230, and at the mirrored places in the east, such as 1753,1070 and 1501,773. The sunken floor still has no shadow along the foot of its ledges, such as ledge-55 and ledge-18. Both roles say that nothing in their files makes the patches."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of Ro'Maeve, map 122/0, for the ticket of 2026-12-31

All 115 cells were looked at. Every way people walk is open, and the east side mirrors the west. Of the four older findings three are fixed (F001, F002, F003) and F004, for compose, is still open. There are two new findings, both low: one for the cartographer and one for compose.

## The ticket

- **F001, the round junctions**: mended in B-7 and N-7.
- **F002, the gate**: mended; no dash shows beside the arch.
- **F003, the south edge**: there on both sides, out to x 84 and x 1960.
- **F004, the shadows in the halls**: still wrong. The patches lie on the flat walks, and the sunken floor has no shadow at the foot of its ledges.

## Routes

- The Sanctuary of Zi'Tah to Hall of the Gods, by H-12, H-11, H-10, H-9, H-8, H-7, H-6, H-5: open all the way; both doors on the causeway stand open and the ring roads pass under it in dashes.
- South plaza to the inner court and the inner ring road, by G-10, G-9, F-9 and by I-10, I-9, J-9: the two arms of the plaza are open. The wedge of paper beside the causeway in H-10 is in a new finding.
- Inner court by the lanes in F-10 and J-10 to the inner ring's south ends in E-11 and K-11: both end at a wall, as on the game map.
- North plaza to the ruins, by G-6, F-6 and by I-6, J-6: open. The floor corner outside the wall is in the same new finding.
- Ruins to the middle ring road, by F-7, F-8 and by J-7, J-8, then under the causeway and into the four side courts: all open.
- Middle ring to the raised strips in D-10 and L-10: the dashes show the chamber under each strip.
- Ruins to the four halls by the stair tunnels in D-7, C-8, L-7 and M-8: both mouths of each are open.
- Ruins to the round junctions and on to the halls, by D-7, C-7, B-7, C-6 and by L-7, M-7, N-7, M-6: open, with clean mouths since F001.
- Round each hall, down its two stairs and into its chambers: open. The chambers without an opening have handoffs.

## What I am unsure of

- **Shadows in the halls**: that they come from the wrong height map is a guess from where they lie.
- **The square end of the second terrace line**: I gave it to compose, as the line itself is drawn as it should be. I do not know why compose tapers the south edge and not this line.
- **Two lines close together in C-9, B-10 and M-9, N-10**: the wall of a hall's chamber and the rim of the ruin's south arm touch for a stretch near (310, 1220). The style guide asks for a gap between two rooms; one of these is no room, so I raised nothing.
- **The diagonal line in each hall**: the game map draws a narrow walk across the sunken floor. The data has only its two broken ends, so I did not ask for it.
- **The outer rim**: the game map has a short second line near (452, 900) to (395, 985) and its mirror in the east. The map leaves it out; the covered way and the ruin's edge take up most of that place.

## What the tools list and is fine

- reach: the six chambers with no opening on the drawn level have handoffs. The walls that cut a data floor stand at the edge of the terraces, which nobody can walk up to.
- doors: _3e2 and _3e3 stand on the open causeway, so there is no line at them.
- drops: the tallest ones listed are the terraces over the alcoves, door frames and the gate's own parts. The two drops of the walker, at (720, 1265) and (1327, 1265), have a way back, so they need no arrow.
- lint: the loose ends are ledges and walls that taper, the alcoves cut at the frame, and the two ends of the south edge.
- decor-check: the gate stands on the plaza's wall and the fountain's ring meets its basin, as the decorator says.
- labels: the arrow of Hall of the Gods starts past the spire, which keeps the gate whole.
""")
