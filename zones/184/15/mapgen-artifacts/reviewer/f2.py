import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The basement now reads as one tower with the floors above it: laid floor, straight walls, round halls as arcs. Every way, door and passage is still open. Two blemishes stay: the free wall ends are cut square, and the great hall's south-east edge is simpler than the data and the game map."
d["changes"]=[{"id":"F002","status":"fixed","why":"every floor and wall is in the built classes; the corridors are straight with clean corners, the round halls and the spiral stairs are arcs, and the doors, the passages at (1024, 704) and (768, 1088), the west end and the way in to the stairs are open as before. Seen on this map only: 184/1 to 184/3 are not in this folder"}]
d["new"]=[
{"role":"compose","cell":"E-7/a2","box":[570,874,606,918],"ids":["wall-tf47f0","wall-t3a0f3","wall-tb78a3"],"severity":"low","category":"design","title":"free ends of built walls are cut square",
"text":"At the open west end of the corridor, (576, 881) and (576, 911), wall-tf47f0 and wall-t3a0f3 end square and stand 1.5 px out past the floor. The free end of wall-tb78a3 at the foot of the spiral stairs, (1040, 1034), is square too. W-10: a wall line that ends in the open tapers to a point. In the last drawing, in the natural class, the same three ends tapered. Right: the last 28 px of each taper, as before. If the editors count these as openings in a built wall, full width is right and this can go. Also in: H-8."},
{"role":"cartographer","cell":"K-8/c4","box":[1398,1014,1466,1084],"ids":["wall-5","floor-1"],"severity":"low","category":"correctness","title":"the great hall's south-east edge loses its inward corner",
"text":"wall-5 runs straight from (1464, 1016) to (1400, 1080). In the texture the floor's edge bends in between, to a corner near (1428, 1044), and the game map draws that corner at about (1426, 1040). The straight line takes in a wedge about 1.8 yalms deep and 7 yalms wide that is no floor, over the size W-07 lets go. Right: two runs that meet near (1428, 1044), without the pillars; the ends at (1464, 1016) and (1400, 1080) stay."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 184/15, after the zone review

F002 is fixed: the basement is drawn as built, like the floors above it. Two new findings, both low: free wall ends cut square (compose, E-7 and H-8), and the great hall's south-east edge drawn as one straight line (cartographer, K-8). All 36 cells were looked at.

## Unsure

- **The passages to 184/1.** The cartographer asks to compare the lines at (1024, 704) and (768, 1088) with 184/1. That map is not in this folder, so I could not. Here the ways run on straight and fade out. The zone review can compare them.
- **Square wall ends.** W-10 asks for a point where a wall ends in the open, but full width at an opening in a built wall. The west end is the edge of the data, so I read it as open.
- **The ledge at H-8.** The end of the stairs looks like the way up to 184/1, though the brief lists no passage there. If the editors know it as one, the line may have to go: E-01 leaves passages open.
- **The west corridor and its branch (E-7 to I-7, G-6, H-6).** The game map does not show them; the data has them as floor joined to the rest, and they are drawn.

## What the checks flag and why it is fine

- Door _543 "wall through": its box is wider than the corridor and stands in the wall on both sides; the corridor is open.
- Loose ends: the open west end, and the inner wall at the foot of the spiral stairs. Only their square shape is a finding.
- Six stubs: the short walls beside the three cell doors.
- Drops with no line: 21 short pieces, 2.6 yalms at most, at the bends and wall edges. By position they fit the foot of the leaning wall; I did not look at each one in 3D.
- The short flights at F-7 and I-8 are ruled as wide as the corridor. At the points I measured, the level floor ends at about the drawn wall and what lies beyond is the leaning wall's foot.
""")
