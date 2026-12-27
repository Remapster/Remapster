import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map matches the data and the game map: all tunnels, caves, the causeway and the seven passages are there and open. The lava lake and the six lava pits read clearly. One blemish: the ways past two of the seven passages have solid sides, the other five dashed ones."
d['coverage'].update({
"F-10":"two round caves with lava pits fit, path runs round both; the way past the passage at (736, 1280) has solid sides: see the finding in F-8",
"G-10":"neck at _1ry open at its true width, cave with lava pit and branch south fit; clean",
"F-11":"way past the passage at (832, 1376) open, dashed and fading; clean",
"G-11":"bend to the passage fits data and game map, open at the cut; clean"})
d['new']=[{"role":"cartographer","cell":"F-8/c2","box":[768,984,812,1026],"ids":["floor-2","floor-5"],"severity":"low","category":"design",
"title":"The ways past two passages have solid sides, the other five dashed ones",
"text":"The ways past the passages at (800, 1024), floor-2, and (736, 1280), floor-5, are drawn with solid sides. The other five (floor-3, floor-4, floor-6, floor-7, floor-8) have dashed ones. All seven are the same kind of tunnel: seen from above with the whole zone in 3D, rock lies over the way at both of these spots too. E-02 asks for dashes where rock lies over the way. Right: put data-covered=\"yes\" on floor-2 and floor-5, so that all seven look alike; their shapes are right and stay. Also in: F-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 63/4 (Lebros Cavern)

All 21 cells looked at. One finding, low: the ways past the passages at (800, 1024) and (736, 1280) have solid sides, the other five dashed ones.

## Checked and fine

- Doors: `svgq.py doors` flags _1rx, _1ry, _1rz, _jr0 and _jr1. The tunnel narrows to a neck there in the data, and the way is open (R-06).
- Drops: the lines listed at the passages are where the data was cut. The tallest other one, 3.3 yalm at (1108, 980), looks like a rock bump on the tunnel wall in the height map; I did not look at it in 3D.
- Height tone: the floor runs from about 30 to 40 yalm and shows no change of tone. One step of tone is 15 yalm, so this is as `mg tone` sets it.

## Unsure

- Lava: no class is named for lava in the style guide. The decorator used `rm-f-canopy`, a darker ochre. It keeps to M-04 and reads well, but the editors may want a class of its own.
- Lava pits: the data has an invisible floor across each of the six pits, so people may be able to walk over them. Nobody checked this in the game. The game map leaves the pits out.
- The two rock pillars in the lake are left out, as on the game map. Nobody reaches them.
""")
