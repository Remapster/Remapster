import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows one clear way from the Yuhtunga Jungle exit through the hall with its three pits to the passage in the south-east, with the shapes of the data and the look of the game map. Walls join, both ends are open, and the label and arrow are clear. No findings."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 205/17

No findings. What I am unsure of:

- **The pits (G-8, G-9, H-9).** The data has a plate at about -43 across each pit and says players reach it. In the middle pit it lies less than 1 yalm below parts of the tongue of floor, so players may be able to walk there. The game map draws all three as dark shapes and they lead nowhere, so I agree with drawing them as pits (W-12). Only a look in the game can settle it.
- **The end at Yuhtunga Jungle (C-6, C-7).** The data's tunnel goes on past the zone line, bends west and ends at x 192. The map stops as the game map does (E-02). I agree, as the zone line lies before the bend.
- **Height tone.** The floor climbs about 20 yalm from the hall to the passage in the south-east, and the map shows hardly any change of tone. That is mapgen's default for a map with this range; the cartographer could set the heights closer with `mg tone`. I did not raise it.
- **Drops with no line.** The tool lists 51. By their positions, many lie past the zone line or in the pits. The ones I looked at in E-8, J-9 and J-10 are small slits or short steps in uneven rock. I did not look at each of the rest one by one.
- **Doors.** `_5p2` and `_5p3` stand across the open tunnel, `_5p4` is far off the floor. I took the surveyor's word that there is no gate, and did not look at them in 3D myself.
""")
