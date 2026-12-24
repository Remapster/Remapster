import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear map that follows the game map closely: every exit, tower, river, bridge, rock mark and name is there, and nothing closes a way. The sea coast is drawn much more stiffly than the rest, in long straight strokes; the northern road can hardly be seen; the other faults are small."
d['new']=[
{"role":"cartographer","cell":"D-11","box":[220,1304,815,1826],"ids":["wall-52","wall-53","wall-54"],"severity":"medium","category":"design",
 "title":"The sea coast is drawn in long straight strokes",
 "text":"wall-52, wall-53 and wall-54 follow the game map's coast in the right place, but with a point only every 15 to 40 px and dead straight strokes between them, for example (407,1364) to (407,1402) and (308,1414) to (384,1426). The game map draws a ragged, natural shore with small bays and points, and the cliffs of our own map are uneven, so the coast looks like a technical drawing beside them (M-02, W-01). Right would be: the same course, retraced from the game map with its small bays and points, so that no straight stroke longer than about 10 to 15 px is left except where the game map is straight too. The water has to follow the new line. Beside the beach, the shore also changes from the thin brown line to a full dark one and back between (949,1555) and (950,1575), wall-t1a918.2; one kind of line along that shore reads better. Also in: B-10, C-10, D-10, B-11, C-11, B-12, C-12, D-12, E-12, B-13, E-13, F-13, I-13, A-14, B-14, I-14, J-14, K-14, L-14; the beach in G-12, H-12."},
{"role":"cartographer","cell":"G-5/a2","box":[834,608,860,628],"ids":["wall-16","wall-17","floor-7","wall-35","wall-18","wall-t021e1.1","floor-8"],"severity":"low","category":"correctness",
 "title":"Two bridges lie a little north of their planks",
 "text":"In the texture and the height map the planks of the north bridge run from y 616 to 622 and x 838 to 852; its sides wall-16 and wall-17 are drawn at y 613 and 620, so the road meets it off its middle. The middle bridge in H-8/b4 is off in the same way: planks y 1064 to 1070, sides wall-18 and wall-t021e1.1 at y 1062 and 1070. Right: both sides on the edges of the planks, the bridge floor with them. South of the north bridge the east bank wall-35 also makes a sharp kink into the river at (847,622), where the texture has the bank at about x 851; the bank should run on straight under the bridge."},
{"role":"cartographer","cell":"G-10/b2","box":[846,1238,886,1300],"ids":["wall-42","wall-43"],"severity":"low","category":"missing",
 "title":"The line between the two ponds stops halfway",
 "text":"The game map draws one line from the north pond to the south pond, about (848,1228), (862,1252), (866,1272), (884,1296), as the edge of the land behind them. Ours ends at (864,1242) with wall-42 and starts again at (869,1282) with wall-43, so two loose strokes hang in the plain land. Right: wall-42 and wall-43 joined along the game map's line, at half opacity like the rest of that land. The outer ends at (800,1242) and (868,1344) stay open, as on the game map."},
{"role":"compose","cell":"I-6/b1","box":[868,610,1230,700],"ids":["road.north-west2"],"severity":"medium","category":"readability",
 "title":"The northern road can hardly be seen",
 "text":"The road is to be the lightest shade wherever it is (L-05), and the game map shows it at a glance. On the high ground in the north road.north-west2 differs from the ground beside it by one to four steps of 255 per colour, for example at x 1090 from y 630 to 684, so a player does not find it. The roads in the south (road.south-west at y 1250) stand out by about 15 to 20 steps and read well. Right: the same difference in the north as in the south. Also in: F-5, G-5, H-5, I-5, J-5."},
{"role":"compose","cell":"I-7/b3","box":[1134,910,1206,924],"ids":[],"severity":"low","category":"design",
 "title":"Small pale patches with hard edges on the open ground",
 "text":"On flat ground small patches of a lighter tone show with hard edges: at (1137,917), (1167,917) and (1202,917) in I-7, (1232,904) in J-7, (1100,942) in I-7, (1300,942) by the east tower and a larger one at about (1328,980) in J-8. Nothing in the texture explains them; the tone should be even there (H-01, H-04). The unreached land floor-27 also shows its straight edges faintly at (800,1242) to (832,1280) in F-10, where no straight shape should show in the plain land (F-01)."}]
json.dump(d,open(p,'w'),indent=1)
c=d['coverage']
c['G-5']='bridge-north lies about 2.5 px north of its planks and wall-35 kinks at 847,622 (raised as low); rocks and terrace ledge sound; road faint'
c['I-6']+='; the road is hard to see here (raised for compose)'
c['F-10']='unreached land behind the north pond, lines at half opacity; its fill shows a faint straight edge (in the compose finding on patches)'
c['I-7']+='; small pale patches north of the hill block (raised for compose)'
json.dump(d,open(p,'w'),indent=1)
