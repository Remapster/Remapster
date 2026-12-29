import json
d={"format":"remapster-review-delta/1",
"summary":"The cave is right: outline, rock island, both dead ends and all six passages agree with the data and the game map, and every way is open. Only a small blemish is left, two sharp hooks in the walls past the north and south-east passages.",
"remarks":{},
"coverage":{
"H-7":"north dead end rounded as on the game map, the two holes high in the rock rightly left out; north-west passage open and fading; low banks without a line are fine, short pieces up to 1.2 yalm with a way round",
"I-7":"north passage open, walls join; the east wall past it has a small hook at (1134, 881), see the finding",
"H-8":"middle way and west dead end follow the data; the banks drops lists here (up to 1.7 yalm) are short, lie along the wall and close no way, and the game map draws none, so no ledge is fine",
"I-8":"east passage open and fading, its bend agrees with the 3D view; boulder at (1108, 1004) rightly left out; top of the rock island right",
"G-9":"end of the west passage, open and fading on both sides; clean",
"H-9":"west way climbs evenly from -10 to 0 yalm, no steps in texture or heights, so plain floor is right and the tone hardly changes; south-west passage open; rock island closed and empty",
"I-9":"narrow way east of the rock island is open at its true width; south wall runs on behind the boulders; south-east passage open, but its south wall has a sharp hook at (1168, 1199), see the finding",
"I-10":"only the faded tip of the wall past the south-east passage reaches in at the top; nothing else belongs here"},
"new":[{"role":"cartographer","cell":"I-9/c4","box":[1150,1190,1174,1218],"ids":["floor-5","floor-6"],"severity":"low","category":"design",
"title":"Two walls past a passage end in a sharp hook",
"text":"The south wall past the south-east passage turns straight down in one corner at (1168, 1199) and ends in a spur, where the passages on the west side and the east one bend softly. It comes from the corner of floor-5 between (1160, 1194), (1168, 1199) and (1169, 1220). The bend itself is right, the 3D view shows the tunnel turning south there. Right would be the same bend in two or three soft steps, as floor-4 has it on the south-west side. The same, smaller, on the east wall past the north passage at (1134, 881), from floor-6. Also in: I-7."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of map 86/4 (Everbloom Hollow)

The map is right and readable. One finding, low: the walls past the south-east and north passages end in a sharp hook.

## Unsure

- **Low banks without a ledge.** W-05 asks for a line at drops of about 1 yalm. The drops check lists 31 places here with none, 1.0 to 1.7 yalm high. I raised none: they are short, lie beside the walls, close no way, and the game map draws none. An editor may see it otherwise.
- **The climb to the west passage** (10 yalm) hardly shows in the tone, as one step of tone is 15 yalm. That is how the shading is set up, so it is no finding.
""")
