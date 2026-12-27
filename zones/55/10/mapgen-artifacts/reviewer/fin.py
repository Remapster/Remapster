import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map closely: shores, island, tunnels and the upper ledge are right, every way is open and every line joins. The passages run on and fade, and the red arrow shows the one drop. Only one small blemish is left, at the boulder in the north-east cave."
d['coverage']['H-7']="ledge, step and red arrow are right (its light border is the stencil's own), the shore below the ledge stays open, narrow as in the data; the fill of the boulder stops short of its line"
d['new']=[{"role":"decorator","cell":"H-7/d2","box":[1050,863,1063,878],"ids":["rock.cave"],"severity":"low","category":"correctness","title":"The paper fill of the cave boulder stops short of its outline",
"text":"rock.cave is drawn about 2 px inside the outline ledge-t4065f, so a strip of the darker floor shows between the fill and the line, on the left and at the bottom most of all. The boulder then looks like a pale patch inside a ring of floor. Right: the fill reaches under the line all the way round, for instance with the same points as ledge-t4065f (1051,870 1055,864 1062,864 1062,877 1051,877)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 55/10 (Ilrusi Atoll)

All 16 cells were looked at. One low finding, for the decorator: the fill of the boulder in the north-east cave (H-7/d2) is smaller than its outline.

Looked at and found right:

- The four doors the check flags are open: the lines it names are the rock beside each opening, as the game's door boxes reach into the rock.
- The drops it lists with no line are mostly 1 to 2 yalm on the banks and at the foot of the rim, or lie at the door frames. The listed ones were judged from their heights and places, not each one in 3D.
- No labels: the game map prints none, and there is no exit to another zone.

Unsure:

- The shore between the tip of the upper ledge and the water (about 1056,943) is only a few px wide on the map. The data has it as narrow, so it is no finding, but a player may read it as closed.
- The upper ledge, at 15.5 yalm, has nearly the tone of the shore 7 yalm below. That follows the tone steps mapgen uses for a map with little height; the line, the shadow and the arrow show the drop.
- The light border of the red arrow pales the ledge's line where it crosses. It belongs to the stencil, so it is no finding.
""")
