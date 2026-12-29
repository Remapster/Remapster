import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is the game map with true shapes: courts, terraces, ramps, gold towers, turrets and names are all there and in place, and every way is open. The tunnels the game map leaves out are added and readable. What is left is the cartographer's: the paved platforms have the colour of natural ground, and two small points at the towers and at the terrace corners nobody can reach."
d['new']=[
{"role":"cartographer","cell":"H-7/c1","box":[986,820,1062,858],
 "ids":["floor-2","floor-3","floor-4","floor-5","floor-19","floor-20","floor-25","floor-26","floor-31","floor-32","floor-37","floor-38","floor-43"],
 "severity":"medium","category":"design","title":"The paved half-round and corner platforms are drawn as natural ground",
 "text":"The upper texture shows grey stone paving on these 13 platforms at 76 yalms, set off sharply from the brown earth of the terraces and courts. They have the class rm-f-floor_field, so they look like earth. The floor colour follows the ground (F-01): these 13 shapes should be rm-f-floor_built. Their ledges are already built lines. The box is the north platform of the centre. Also in: H-10, F-8, G-8, E-8, I-8, J-8 (the centre's other three and Falconeye's), F-5, G-5, F-6, G-6, H-5, H-6 (Rabbitear), I-5, J-5, I-6, J-6, J-7 (Spiderleg), I-10, J-10, I-11, J-11 (Tigermaw), F-10, G-10, F-11, G-11, H-10, H-11 (Wolfsnout). The strips of terrace behind them (such as floor-6 to floor-12) are earth and stay as they are."},
{"role":"cartographer","cell":"G-5/b1","box":[868,574,924,592],
 "ids":["floor-18","floor-24","floor-30","floor-36","floor-42"],
 "severity":"low","category":"correctness","title":"Pale strip and missing court floor in front of the five tower doors",
 "text":"Between the gold tower and the gap in the curved wall the laid floor of the tower runs on as a pale strip, with bare paper on both sides of it. In the texture at Rabbitear the stone ends at the door, y about 580; from there to the gap the ground is the court's earth, and it also fills the small corners inside the curved wall south of y 576. The walkable floor has it there too. Right is: the laid floor ends at the door, and the court's natural floor goes on through the gap up to it and into those corners. The empty places north of y 576, where the data has no floor, stay paper. The decorator's handoff tower-necks says the same of the strip. The box is Rabbitear; also in: J-6 and K-6 (Spiderleg), J-10 and K-10 (Tigermaw), G-11 (Wolfsnout), E-8 (Falconeye)."},
{"role":"cartographer","cell":"H-4/a4","box":[930,536,1000,613],
 "ids":["wall-t13253","wall-t5b9f9","wall-t4078f","wall-te2fd3"],
 "severity":"low","category":"design","title":"Four terrace corners nobody can reach have lines at full strength",
 "text":"Your handoffs cut-off-terrace-rabbitear, -spiderleg, -tigermaw and -wolfsnout say that no way leads up to the piece of terrace between tower and vault, and reach finds none either. A part players cannot reach steps back: its lines have half their opacity, its floor stays (F-03). Split each of these four outer walls at the vault and put data-unreached=\"1\" only on the stretch from the vault to the tower: wall-t13253 from 998,612 to 930,538; wall-t5b9f9 from 1309,667 to 1384,733; wall-t4078f from 1309,1381 to 1382,1313; wall-te2fd3 from 998,1437 to 930,1508. The ledges below (ledge-t9799d, ledge-26, ledge-t174ba, ledge-41) also bound the court people walk in and stay at full strength. If you know a way up, say so instead. Also in: G-4, H-5, J-5, K-5, K-6, K-10, J-11, K-11, G-12, H-11, H-12."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 96/2, Fort Karugo-Narugo [S]

The map is in good shape. All 56 cells were looked at. Three findings, all for the cartographer: one medium (paved platforms in the colour of natural ground), two low (floor in front of the tower doors, lines of the terrace corners nobody can reach).

## What the checks flag, and why it is no finding

- lint, 20 loose ends: the edges of the ramps. They end where the ramp meets the ground, as in the height map and on the game map.
- doors, 31 without a line: they stand in open tunnel mouths and tower doors. The 14 with lines across are doors at 68 yalms under a terrace at 76; the lines belong to the terrace or are the tunnel's own dashed sides.
- drops: the tall ones lie inside the gold towers, under the ramps, or at the roofs of the chambers in the east.
- leaders: the leader of The Spiritwell crosses five lines where the rule allows one. The game map draws it on this way, and from every place outside the centre it would cross the walls there. Accepted.
- reach: the four places cut off are the terrace corners. The reason holds; how they are drawn is a finding.

## Unsure

- Severity of the platforms: a player finds the way either way. It is medium because 13 large shapes have the wrong ground by F-01.
- Whether F-03 is meant for pieces as small as the four terrace corners (about 235 square yalms each). For the editors to say.
- The two chambers in the east: tunnels at 76 and chambers at 68 cross, and with dashed lines alone nobody can tell that they do not join. The style guide has no sign for it, so it is no finding.
""")
