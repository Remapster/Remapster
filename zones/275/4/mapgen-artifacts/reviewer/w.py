import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The halls, corridors, terraces and passages stand where the data has them, every way is open and every wall joins. Three things are off: the low platform in the west hall reads as a solid block, two passages are dashed though nothing lies over them, and three low steps in the great hall have lines the style guide leaves out."
d['coverage'].update({
"F-7":"only the west edge of the great hall, straight and joined, clean",
"G-7":"corridor opens into the hall; pillar, ledge pair and red arrow match the heights 178, 176 and 170 yalms; step-1 and step-2 are low steps with lines",
"F-8":"platform fills most of the hall as a solid block though people walk on it; hall, corridor and door _7mk are open and joined",
"G-8":"west mouth open between the slanted walls, south pillar and ledge pair right; the three step lines cross the floor",
"H-7":"terrace edge meets the slanted wall, passage corridor east open, clean",
"I-7":"both passages to 275/5 run on and fade, solid like the way they show, clean",
"H-8":"east side and corridor join; arrow heads lie on the low floor; the raised foot of the east wall (1.6 yalms, 8 px deep) is rightly left without a line, a nook along the wall",
"I-8":"corner joins, passage south to 275/8 open and fading, clean",
"G-9":"corridor and hall join, clean",
"H-9":"hall joined, east door _pm6 open as in the data; root and its hole rightly left out (L-09), and nobody can drop through to floor below",
"I-9":"passage east to 275/8 is dashed, but only its own ceiling lies over it",
"G-10":"hall joined, south door _7mi open; the same door model stands in the other passages, so open is right",
"H-10":"closed corner hall and its two corridors join, clean",
"G-11":"passage south to 275/7 is dashed, but only its own ceiling lies over it"})
d['new']=[
{"role":"decorator","cell":"F-8/b1","box":[719,971,753,1005],"ids":["platform","platform-top"],"severity":"medium","category":"wrong",
"title":"The low platform reads as a solid block that fills the west hall",
"text":"platform is a closed dark outline, 34 px across in a hall 46 px wide, filled with the paper colour, so it looks like a block people cannot walk on. In the heights its outer edge is only a kerb of about 0.3 to 0.6 yalm (189.9 to 190.5), and the middle rises to about 191.5 in low steps, with a small flight on its east side: people walk over all of it. The paper fill is for things that are not floor (L-01), every floor people can walk on shows (F-02), and a kerb has no line (W-05). The game map draws nothing here. Right: the hall's floor colour runs through under the whole platform, without the paper fill and without the dark outer outline. If the raised middle is to stay as a mark, draw platform-top alone, thin and unfilled."},
{"role":"cartographer","cell":"G-11/d1","box":[920,1331,936,1367],"ids":["floor-4","floor-5"],"severity":"medium","category":"wrong",
"title":"Two passages are dashed though nothing lies over them",
"text":"The sides of the ways past the south door (floor-4, to 275/7) and the east door (floor-5, to 275/8) are dashed, while the other four passages have solid sides. Dashes mean that rock, a building or a gate lies over the way (E-02, L-05). mg view of the whole zone, from inside and from above, shows both as ordinary corridors with only their own ceiling, just like the passage north to 275/1. compose has judged the cover wrong. Right: put data-covered=\"no\" on floor-4 and floor-5, so that their sides go on solid and fade out like the others. Also in: G-10/d4, H-9/d3, I-9/a3 (floor-5, box 1079, 1172 to 1115, 1188)."},
{"role":"decorator","cell":"G-8/b1","box":[847,918,925,1058],"ids":["step-1","step-2","step-3"],"severity":"low","category":"design",
"title":"Three low steps in the great hall have lines",
"text":"step-1, step-2 and step-3 each trace one step of about 0.3 to 0.6 yalm with broad floor between, as handoff hall-low-steps says. Low steps have no line, except where the game map draws them (W-05), and it draws none here. They are no flight of stairs either, whose lines stand 4 to 6 px apart (F-08). Their many small corners wander over the floor and look like a scan. Right: plain floor from the west mouth to the pillars, without these three lines. Also in: G-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 275/4

The map agrees with the data and the game map: all ways are open and all walls join. Three findings: two medium, one low.

Unsure of:

- **The red arrows in the great hall.** The heights show steep faces from 178 to 176 to 170 yalms and no railing, so I left the arrows. Whether the game lets people drop there was not tested.
- **The platform in the west hall.** The heights and the walkable floor say people can walk on it. Whether the device that hangs over it stops them in the game was not tested.
- **The root in the northeast hall of the south ring.** It is left out, as the game map does and as L-09 has it for roots. It is large, and the editors may want it as a landmark.
""")
