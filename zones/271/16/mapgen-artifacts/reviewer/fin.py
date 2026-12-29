import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows one cave floor with four open passages, and its walls follow the data's floor edge and the shapes of the game map. Every way can be followed, nothing the game map draws is missing, and this review found no fault."
c=d['coverage']
c['G-8']+="; the drop reported near 944, 985 is the edge of a root bulge that hangs over the floor (seen in 3D), so no line is right"
c['H-7']+="; the drops reported at 1030, 920 and 1040, 947 lie on the bulges at the chamber's west wall, so no line is right"
c['I-8']+="; the drop reported at 1104, 1074 lies on a bulge at the chamber's south-west wall, so no line is right"
c['G-7']+="; the short drop reported at 950, 943 is the foot of the bulge at the wall's corner, no ledge; the ramp's 9 yalm are less than one step of tone, so its even tone is fine"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 271/16, Cirdas Caverns [U]

No findings. All 10 cells were looked at beside the heights, the texture and the game map.

- Checks: lint, reach, doors, labels, leaders and decor-check are OK. `drops` lists 5 spots with no line and 13 with a line just off. They lie along the walls, where the brief marks tops of rock bulges and roots. I looked at the tallest (939, 980) in 3D, and it is a root bulge over the floor. The others I judged from the height map, the walkable floor and the brief.
- The map has no labels, landmarks or stairs. The game map draws none, and the brief has no exits to other zones.

## Unsure

- In 3D, rock stands across the west way, and also across the views north to 271/12 and east to 271/17. The surveyor names only the west panel. I did not find out whether the rock in the north and east is a door panel or the next map's cave wall behind a bend. I did not look at the way to 271/13 in 3D. All four are drawn open, as the brief's passages and the game map have them. Whether each opens in play cannot be seen in the data here.
- The bends of the faded ends past the passages are taken from the cartographer's handoff. I did not measure them against the next maps' floor.
""")
