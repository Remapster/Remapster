import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right and complete: the tunnels, the three rock cores, the pool and the passage to map 160/7 lie as in the data and on the game map, every way is open and every wall joins. The one fault is for compose: the east tunnel climbs about 30 yalm and shows no change of tone."
d['coverage']['I-9']="foot of the climbing tunnel: walls join, way open; the climb begins here with no change of tone, see the finding in I-8"
d['coverage']['I-8']="climbing tunnel: both walls clean, way open, rightly no stairs; no change of tone along the climb, see the finding"
d['new']=[{"role":"compose","cell":"I-8/c3","box":[1100,928,1300,1138],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The long climb in the east tunnel has one flat tone",
"text":"The east tunnel rises from about -15 yalm at (1100, 1119) to about 14 at the passage to map 160/7 (1280, 928), by the height map. On the finished map the floor has the same colour at its foot, in the middle and at the top: #eac883, the colour of the main floor. H-02 asks that a long ramp goes from shade to shade along its length. Right would be the plain tone at the foot and lighter shades up to the passage, with the fading piece past it in the last shade. The cartographer reports (handoff ramp-tone) that a highest point of 16 and a split floor changed nothing, so it is not for the drawing. Also in: I-9, J-8, J-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 160/9, Den of Rancor

All 20 cells were looked at. The map can go on: one finding, low, for compose.

- **East tunnel**: it climbs about 30 yalm to the passage to map 160/7 but keeps one tone; H-02 asks for shade by shade. I measured the colour on the finished map. That setting the heights does not help is the cartographer's word; I did not try it.

## Unsure

- **Severity of that finding**: low, as nobody goes wrong there. An editor may see it as more.
- **The hollow west of the pool** (D-8): drawn as water, as on the game map. The data has no water there, only a dark bed about 4 yalm under the rim. I followed the game map.
- **Drops**: the tool lists 10 without a line. Eight are the bed and banks of the pool. The other two, at (868, 856) and (1025, 731), lie just beside a drawn wall. I raised none.
""")
