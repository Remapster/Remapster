import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave reads clearly and matches the texture map: every way the data and the game map have is open, walls join, and pools, pits, exit and label are in place. The spots nobody reaches are drawn at half opacity behind their cliff or pit. Two blemishes are left: light slivers inside the pits, and one floor tone for a cave that climbs about 40 yalms."
d['new']=[
{"role":"decorator","cell":"H-9/c2","box":[1025,1128,1045,1150],"ids":["pit.91","pit.87","pit.90","pit.92","pit.t26981","pit.54","pit.72","pit.80"],
 "severity":"low","category":"design","title":"Pit fills stop short of their outline",
 "text":"The brown fill of these pits stops short of the ledge line round it, mostly on one side, so a light sliver of floor shows inside the pit and the fill looks misplaced. Seen at zoom 4 in H-9 and I-9, for instance along the lower left of pit.87 and pit.91. Right: each fill runs out to the middle of its ledge line all round, so that the line covers its edge. Keep the ledges and the pits where they are. Also in: H-4, H-7, G-8. Look at the other pit fills for the same."},
{"role":"cartographer","cell":"G-11/d2","box":[905,1340,1012,1427],"ids":["floor-1"],
 "severity":"low","category":"design","title":"The whole cave has one floor tone, though it climbs about 40 yalms",
 "text":"Measured in map.svg, the middle of the floor has the same colour everywhere: the entry tunnel at about 21 yalm, the south hall at about 0, the great hall at about -5 and the crossing in I-6 at about -15. H-01 and H-02 ask for lighter high floor and darker low floor. mg tone shows no point set, and its default points run from -65 to 55 yalm, far wider than this cave (-17 to 24). Right: the entry tunnel a shade lighter and the northeast caves a shade darker than the halls, with the main floor plain. Try closer lowest and highest points with mg tone. If compose still gives one shade, say so in the reply; then it is not yours to fix."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 213/0 (Labyrinth of Onzozo)

All 32 cells looked at. Two new findings, both low; nothing blocks a way.

## Checks
- lint, doors, labels, leaders and decor-check: clean.
- reach: 49 places, all listed as meant. The reasons hold: pits, two caves on a cliff, two short dead ends behind a pit, floor behind two pools.
- drops: 91 beside walked floor without a line, the tallest 2.8 yalm. I looked at the pictures of every cell, not at each of the 91 spots. The tallest are at huts, shells, rock slabs outside the wall, the foot of the rock wall and the way past the exit. None that I saw is a cliff across a way.

## Unsure
- Floor tone: the cartographer can set the three heights, but I did not test whether that gives more than one shade here. The cave is one connected floor, so the cause may be in compose.
- The game map is faint and may lie off the data, so positions were judged by the texture and height maps. It does not show the pits, pools, huts, the north cave or several of the outer dead ends.
- The huts were judged from above and by the decorator's handoff; I did not check them in 3D.
- Three large fan shells are drawn. Smaller shells and the big skeletons in the great hall and the west hall are not. The style guide leaves such decorations open, so this is no finding.
""")
