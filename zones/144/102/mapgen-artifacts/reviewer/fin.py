import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map reads well: one bare cave arena, closed all round by a natural rim that lies on the foot of the rock, with one open way north to Palborough Mines. No fault in the drawing. One question for the editors: whether the exit works in one direction only."
d["coverage"]["H-5"]+="; whether the exit is one-way is asked in a finding"
d["new"]=[{"role":"data","cell":"H-5/b2","box":[931,562,1122,652],"ids":["exit.zone_line:z402"],"severity":"low","category":"correctness",
"title":"Is the exit to Palborough Mines one-way?",
"text":"The brief marks z402 as an exit people only leave by, and E-09 gives the mouth of such an exit a red arrow. The map has only the brown exit arrow. The decorator's handoff exit-two-way reads z402 and z403 as a pair, with zone_from_2 at (1024, 946) as the arrival point, so that people come in here too. That is plausible, but nothing in this folder confirms it. If people arrive this way, the map is right as it is; if they can only leave, a red arrow belongs at the mouth, pointing north."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 144/102, Waughroon Shrine

All 34 cells were looked at. No fault in the drawing; one low question for the editors.
lint, reach, doors, drops, labels, leaders and decor-check are clear.

## Routes

- Exit to Palborough Mines to the arena's south end: H-4, H-5, H-6, H-7, H-8, H-9, H-10, H-11. Open all the way, no line across. Raised: whether the exit is one-way.
- Round the rim from the exit and back: G-5, G-6, G-7, F-7 to F-11, G-11, H-11, I-11, J-11 to J-7, I-7, I-6, I-5. Closed all round. Heights and texture show no second way out.

There is no other exit or named place, and no game map to lay beside the map.

## Judged from the handoffs

- way-north-sides: the solid sides of the way past the exit are right. In a cave E-02 (walls.html) has them solid; dashes are only for a gate, a building or an upper floor.
- way-north, way-past-exit, rockfall: a short piece is enough where no game map draws the way, so the rest is rightly left out.
- rim-by-hand: the line lies on the foot of the rock in the height map; the nooks left out are small (W-07).
- bare-arena: the texture map, the height map and two 3D views, to the east or west and opposite, show only floor and rock.

## Unsure

- Whether people also arrive by the exit: the data marks it as leaving only, the decorator reads it as two-way. Not confirmed in the game.
- The rim was compared with the height map by eye, not measured.
""".replace("two 3D views, to the east or west and opposite,","two 3D views (from H-9 and H-7)"))
