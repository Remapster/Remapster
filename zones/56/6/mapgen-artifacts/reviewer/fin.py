import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Ways, levels, water, rope bridges and all passages match the data and the game map, and every spot can be reached. Two small things are left: a rock in the round cave without an outline, and two lofts nobody can reach drawn at full strength."
d['coverage'].update({
"F-7":"two store chambers with lofts and stairs, tunnels and pillars as in the data; the east loft at 816,858 has no stair (3D view agrees), its lines should be paler: see the finding",
"G-9":"round cave, tunnels and bend as in the data; the rock at 853,1137 has no outline: see the finding",
"H-9":"door _jk6 open between its jambs (wall-37 is a jamb, no stray stub), junction with pillars, store chamber with two lofts and stairs; clean",
"G-10":"spiral chamber with its drop line wall-34, pillars, store chamber with two lofts and stairs; clean",
"H-10":"store chamber; the west loft has no stair (3D view agrees), its lines should be paler: see the finding in F-7"})
d['new']=[
{"role":"cartographer","cell":"G-9/a2","box":[846,1130,860,1143],"ids":["floor-1"],"severity":"low","category":"missing",
"title":"The rock in the round cave has no outline",
"text":"A rock about 6 yalms across stands free in the round cave at 853,1137. Its top is at 12 to 15 yalms, over floor at 9.6, so it is 3 to 5 yalms high; mg view from 852,1160 to the north shows it, and people walk round it. The map shows plain floor there. The smaller pillars in the tunnels, such as wall-14 and wall-18, have an outline. The game map leaves this rock out, but W-05 asks for a line at such a drop. Right: one simple closed natural outline (rm-s-wall) with the floor cut out inside, no hole or pit mark. The traced line wall-tf3713 has most of its shape, with a gap in the west."},
{"role":"cartographer","cell":"F-7/d1","box":[806,844,828,874],"ids":["floor-7","wall-76","floor-12","wall-85"],"severity":"low","category":"design",
"title":"Two lofts without a stair are drawn as if people could reach them",
"text":"The east loft here has no stair, as loft-no-stair-north says, and the 3D view shows only crates at its foot. So nobody can reach it, but its lines have the same strength as those of the lofts with stairs. F-03: a part players cannot reach steps back, with its lines at half opacity and its floor as it is. Right: data-unreached=\"1\" on wall-76 and wall-85; shapes and floors stay. Also in: H-10, the west loft at 966,1240 to 984,1266 (floor-12, wall-85)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 56/6, Periqia

The map is in good order. All 14 cells were looked at; there are two findings, both low.

Unsure of:

- **Rock in the round cave (G-9/a2):** the game map leaves it out, W-05 asks for a line. It is low because the cave is wide and nobody goes wrong there.
- **The two lofts without a stair (F-7, H-10):** neither the pictures nor the 3D view show a stair. Whether F-03 is meant for something as small as a loft is for the editors to say.
- **Lofts as a whole:** the game map draws the six store chambers as plain outlines. The lofts are floor people walk on, so F-02 lets them show, but they are the busiest thing on the map.
- **Passage to 56/2 (G-6):** open here by the data and the brief, closed on the game map. Left as it is.

The checks: lint names three short door jambs, which are right. Drops lists natural slopes, crates and posts under the lofts, and things in the water; only the rock in the round cave became a finding. Reach names two places at the east edge, both explained: the pool bed and the rock with the way past it to the north.
""")
