import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The changes this run was for are on the map: eleven bare trees, fifteen mounds with a door where each opens, the signs with their box, the closed plateau ledge with two red arrows, and the banner of Jeuno. No fault is left for a role. The numbers over the doors sit on the arches, and one lies on a ruin wall; that is for compose."
d['remarks']={
"cartographer:burrows-taken-out":"followed: all fifteen dashed burrows and their arches are gone, the downs run on as open floor",
"cartographer:plateau-ledge-whole":"followed: ledge-t40f9c runs in one line from wall-1 to wall-2, no gap left",
"decorator:z2x8-leader-slanted":"overtaken by the later necropolis-hills, which wants no leader at the mounds: the finished map shows no name and no leader there, so nothing is left to slant",
"decorator:necropolis-hills":"followed: fifteen hills and doors at the listed px and in the listed order, no arrow left at the mounds, the island keeps its arrow, Coveffe Barrows moved. The numbers that compose adds sit on the arches: a new finding",
"decorator:trees-bare":"followed: tree.1 to tree.11 are bare trees of about 60 to 70 px, the Aged Arbor is as before",
"decorator:plateau-drop-arrows":"followed: one red arrow points south at (748, 751), one east at (814, 660), both clear of road, ruins and trees"}
d['changes']=[{"id":"F010","status":"fixed","why":"the arrow of z2xi and the arch are gone from the finished map; nothing stands between the hill and the chalk wall"}]
d['new']=[
{"role":"compose","cell":"G-6/b4","box":[886,790,914,816],"ids":["sign.exit.zone_line:z2xa.number","wall-36"],"severity":"medium","category":"readability",
"title":"The numbers over the mounds' doors sit on the arch, one also on a ruin wall",
"text":"At all seven doors the foot of the number touches the top line of the arch, and its glow blots out that part of the door, at the south-facing ones a piece of the hill's line too. At z2xa the number also lies across the ruin wall wall-36, whose west half fades away. E-12 shows the number over the door with a clear gap, and the ticket asks that each number stand clear of walls. Right would be about 4 px of free ground between arch and number, and for z2xa a place beside the wall, such as to the left over the door at about (876, 798). Doors and hills stay where necropolis-hills sets them. Also in: F-5, D-6, I-6, H-7, G-8, J-10. The 3 on the island is fine."},
{"role":"compose","cell":"H-4/d2","box":[952,494,1148,524],"ids":["teleport.maw_present_right:84"],"severity":"low","category":"design",
"title":"Batallia Downs [S] stands far from its Cavernous Maw",
"text":"The name stands about 100 px north of the maw at (1049, 620), with the rock wall between them. N-02 wants it beside its place, and N-10 calls about 40 px near for this lettering. There is free paper just behind the wall, about (1100, 558), between two grid lines and about half as far away."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0, Batallia Downs (105/0)

All 82 cells looked at. What the ticket asked for is on the map. F010 is fixed. Two new findings, both for compose: the numbers sit on the doors' arches, and at z2xa on a ruin wall (medium); the name Batallia Downs [S] stands far from its maw (low). Nothing goes back to a role.

## Routes

- Jugner Forest to the downs: F-9, F-8. Open; the ruin wall at F-8 leaves the way beside it free.
- Downs to Upper Jeuno: F-7, G-6, H-6, H-7, I-7, J-7, J-8, K-8, L-9, M-9. Along the road, through the arch and between the piers onto the bridge. Clear.
- Downs to Rolanberry Fields: K-9, L-10, K-11, K-12. The gap in the ruin wall reads as a way, the gate is open.
- Beaucedine Glacier to the downs: E-4, F-5, F-6. Down over the ledge only; both red arrows say so.
- North-west plateau to the Aged Arbor: F-5, E-5, D-5. Open.
- Terrace between the ledges: F-6, G-6, F-7. The road leads up between the two ledges. The four gaps closed without a try in the game are cliff in the height map as well.
- Downs to the west valley and its mound: E-8, E-7, D-6. Open to the door.
- Downs to the seven doors into The Eldieme Necropolis: F-5, D-6, G-6, I-6, H-7, G-8, J-10. All can be reached, F-5 only from the plateau. Raised: the numbers on the arches.
- Downs to the southern field: I-9, J-10, I-10. Through the gap in the chalk wall.
- Cave at K-7: a covered way with a closed end.
- Island: J-11, I-11. Only through the necropolis; its number stands at the mouth.

## What I am unsure of

- **Banner of Jeuno**: it stands in the west, about 1350 px from the exit to Upper Jeuno, while N-16 wants it near. `svgq.py banner` finds no other free place, even without the hidden necropolis names, so I raised nothing. The decorator's other place at (1528, 1475) needs Rolanberry Fields to move about 45 px. An editor may want to choose.
- **Numbers 1, 2 and 3**: I cannot check from my files that each door has the right map of the necropolis.
- **Arrow on the island**: necropolis-hills keeps it. With its name gone it points out to sea with nothing at its tip.
- **Mound at E-8**: its door opens toward the valley wall a few px away. It stands at the px the editors set.
- **Lord Bolicevre Bridge**: the game map's small print also allows Bolieevre.
- **Cave at K-7**: nobody knows where it leads.

The tools' other lines: the tall drops with no line are the cut edges of the burrows under the mounds, and the feet of rock hills and ruins; the loose ends are ruins, ledges and coast ends. The leaders and labels that svgq calls NOT OK are nearly all the necropolis names, which the finished map does not show; names on the sea are meant to be there, and Coveffe Barrows touches only the soft edge of the road.
''')
