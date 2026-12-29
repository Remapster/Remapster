import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All 23 ways of the original whose exits are gone here end at a wall, with no floor, arrow or name left behind them, and nothing else in the drawing differs from the original. The one fault is in the shading: the floor's tone hardly shows its height any more, so low courts look like the terraces above them and the four high outer islands look sunken."
d['coverage'].update({
"S12":"the two covered ways under the south terraces are closed: wall-421 and wall-397 run on unbroken where the openings were, nothing dashed left behind",
"S13":"wall-322 shuts the short way from the landing to the Hall of the Gods at y 1500; the hall keeps its shape and has no name",
"S14":"wall-313 shuts the landing at the foot of the south-east tower, floor-314 is gone, nothing behind it",
"whole":"same ways, walls and landmarks as the original and as this zone's game map; no exits, so no arrows or names; the height tone is nearly gone, see the finding. Lint's loose ends and the drops without a line are at walls that changes.md lists as unchanged from the approved original; the islands in reach are joined by portals only, and the spokes and ring stand on the game map"})
d['new']=[{"role":"compose","cell":"F-5/a3","box":[662,597,758,731],"ids":["floor-300","floor-303","floor-297","floor-294","tone.light"],
"severity":"medium","category":"readability","title":"The floor's tone no longer shows its height",
"text":"H-01 asks for lighter high floor and darker low floor. Here nearly all laid floor has one colour: the lower courts at about 24 yalm (915,698; 778,798; 1286,1170) and the middle court at about 2 yalm (1382,1105) are #dbd5c6, exactly like the terraces at 40 yalm (752,775). In the original those courts are clearly darker than the terraces. The outer islands, the highest floor at 68 to 70 yalm, have the bare natural floor colour #c3b8a3 with no lightening, darker than the land round them (#ccc3af), so they read as sunken. In the original the north-west and west ones are lightened to about #f0d9a9. The three heights are not the cause: `mg tone` gives nearly the same for both maps (main floor 41.09 here, 39.37 there, a step of 5.45 yalm), which puts these islands five steps above the main floor and the courts three or more below it. But in map.svg the mask rm-tone-light is 0 on the north-west, west and east islands. Right looks like this: the courts visibly darker than the terraces, and all four outer islands lighter than the main floor, in this zone's own colours. Also in: E-9, I-5, J-5, L-8, G-5, F-6, J-9, K-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 289/0

One finding, medium, for compose: the floor's tone hardly shows its height. All 23 closed ways are right.

Unsure of:

- Whether the weak tone is meant for this zone's colours. F-09 asks the editors to look at the floor of the first Escha maps again, so they may want to decide it. The cause inside compose is not known to me; I only saw that its mask is empty where `mg tone` expects light floor.
- The original itself lightens only the north-west and west outer islands, not the north-east and east ones, though all four are at 68 to 70 yalm.
- The four spokes stay behind closed ways. E-11 leaves out what lies behind a closing, but the original already had them as unreached parts and this zone's game map draws them, so I accept it.
- The eight alcoves under the terraces: 3D shows a shallow recess with a blank face at the one I looked at (F-9). I took the other seven as the same.
""")
