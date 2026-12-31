import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean, square map of 25 halls and corner corridors. All ways are open where the data has a doorway, all walls join, and the partitions of the seven halls match the 3D view. The only fault is that the free ends of the partitions are cut off square instead of narrowing."
d['new']=[{"role":"compose","cell":"H-5/d3","box":[984,664,1064,744],
"ids":["wall-t9d47d","wall-t99c59","wall-te33f4","wall-tc2eaf","wall-t445c0","wall-t965fe","wall-t090dd","wall-tf3010","wall-t609b4","wall-tce8ef","wall-t6c78b","wall-te677d","wall-tc99c3","wall-tc9bf1","wall-t6dd5a","wall-t20747"],
"severity":"low","category":"design","title":"Free ends of the partitions are cut off square",
"text":"The partitions end in the open at 21 places, for instance wall-t9d47d at 1060,668 and 1060,740 and wall-t99c59 at 1024,704. There the line keeps its full 3 px to a square end. By W-10 a short built wall that ends in the open narrows to half its width over its last quarter. The lines in drawing.svg are plain, as the guide asks, so the narrowing is missing in map.svg. Right: each free end narrows; the ends that meet a wall or another partition stay as they are. Also in: E-5, F-5, E-6, F-6, H-6, H-7, J-8, K-8, H-9, E-10, F-10, H-10, E-11, F-11, H-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 77/3 (Nyzul Isle)

One finding, low, for compose: the free ends of the partitions are cut off square (W-10).

## Routes

The map has no exit, passage or name, so the walk starts in the largest floor, the halls, at the north.

- North hall (G-4) west round to the hall at 864,864: F-4, E-5, F-6, F-7, G-7. All doorways open; nothing raised.
- North hall (G-4) east round to the same hall: H-4, H-5, H-6, H-7, G-7. Open; nothing raised.
- Hall with the round base at 864,704 (G-6): open to the west and the east only. The walls north and south looked like missing doorways in the floor data. The 3D view from the hall above shows brick wall with a pillar: cleared up.
- Hall at 1024,864 (H-7) east round to the hall at 1024,1184 (H-9): I-7, J-7, K-7, J-8, K-9, J-9, I-9. Open; nothing raised.
- Hall at 1344,1024 (J-8) west to the hall at 1024,1024 (H-8): I-8, H-8. It ends at the gate recess at 944,1024. The 3D view shows shut door leaves: cleared up.
- Hall at 1024,1184 (H-9) west round to the south hall (G-12): G-9, F-9, E-10, F-11, F-12, G-12. Open; nothing raised.
- Hall at 1024,1184 (H-9) south to the south hall: H-10, H-11, H-12, G-12, and west to the round base at 864,1344 (G-10). Open; the gate at 784,1344 (F-11) closes the way on to the west hall: cleared up in 3D.

## What I checked in 3D and in the data

- The partitions of all seven halls, from above, and the links from them to the hall walls in the floor data: they are where the map has them. The extra panels at 740 to 776,668 and at 988,1220 to 1256 are real, and no other hall has one.
- The two shut gates, and the wall between two halls at 864,624 and at 1024,1104. The other six such walls I judged by the handoff and the texture.

## Unsure

- The gate at 784,1344 (F-11) looks shut and the data has no door there, so the wall line follows E-01. The same leaves stand in doors that do open, so only the game can tell. An editor may want to try it.
- The gate at 944,1024 (H-8) is the same case, but the data has no floor of this map behind it.
- There is no game map to compare with, so nothing says whether the game names any hall or marks the round bases.
""")
