import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The whole desert is drawn as reached floor with full lines, and every number line stands clear, close to its own name. The seven red arrows of ruin-drop-arrows are there and point into the trenches. One way is shut by mistake: a ledge crosses the mouth of exit z3hc, where steps lead up to the doorway."
d['remarks']={"decorator:ruin-drop-arrows":"followed: all seven arrows stand at the given spots at size 0.3, each points from the covered way into the trench, and the mouth at D-12 and the other mouths have none"}
c=d['coverage']
c['G-5']="leader of z3he ends inside its own dashed way; it crosses the cliff and the side of that way, explained in quicksand-names-far; ruin joins"
c['H-8']="court, stairs, pit and dashed ways meet the trench mouths; the south-west trench is reached from the court"
c['D-12']="ledge-12 shuts the mouth of z3hc, where steps lead up: raised"
c['C-10']="Map #5, #6 stands clear; the lower leader touches the end of ledge-4: raised"
c['D-11']="plateau drop arrow keeps its head on Scorchvale; red arrow of z3ho points right; the ruin's square ends are F006"
c['E-6']="cliff follows the data; the trench end is open beside the slab line, a doubt on the way in is in the report"
d['new']=[
{"role":"cartographer","cell":"D-12/c1","box":[518,1484,536,1497],"ids":["ledge-12","wall-175","wall-177"],"severity":"medium","category":"wrong",
 "title":"ledge-12 shuts the mouth of exit z3hc, though people can walk up there",
 "text":"ledge-12 runs from (522, 1493) to (533, 1493) right across the mouth of the covered way to z3hc and joins wall-175 and wall-177, so the plateau ruin looks closed there and its brown exit arrow has no way to it. The other mouths with such a ledge have a red arrow; this one rightly has none, as ruin-drop-arrows says people can walk up beside the drop. The data agrees: along y 1492 the ground climbs from 6.8 yalm at x 522 by 7.4, 8.0 and 8.9 to 9.7 at x 527, the level of the covered way, and the 3D view from (519, 1488) to the east shows steps up to the doorway. The brief lists no drop here. Right (E-01, W-05): the mouth is open between the two dashed sides, about x 524 to 532, like the open mouths of the other covered ways, for example at (780, 821). wall-175 and wall-177 end at its two sides. The drop of 2.9 yalm beside the steps faces into the trench at y 1490 and needs no line across the mouth."},
{"role":"decorator","cell":"C-10/d4","box":[418,1330,436,1343],"ids":["exit.zone_line:z3ho"],"severity":"low","category":"readability",
 "title":"The leader of z3ho touches the end of ledge-4",
 "text":"The leader from Map #5, #6 to its dot at (431, 1339) runs along the lower end of ledge-4 at (425, 1335) and touches it, so the two read as one line. Right (N-11): the leader keeps a few px from the ledge, for instance with its dot lower, inside the end of the dashed way at about (432, 1348). The ledge stays as it is."}]
d['changes']=[
{"id":"F006","status":"open","why":"the two ends at (491, 1430) and (501, 1430) are still square at full width. The comparison has changed: the open ends at (692, 779), (436, 1322) and (883, 1162) are now square too, while those at (1237, 1098) and (1237, 1109) narrow to half their width. The same kind of trench end is drawn in two ways; W-10 has to say which holds"},
{"id":"F007","status":"fixed","why":"at zoom 16 the floor reaches the wall line all the way to the first dash at (1679, 985); no strip of paper is left there"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 125/0 Western Altepa Desert

All 68 cells were looked at. F007 is fixed, F006 (compose, low) stays open. Two new findings: one medium for the cartographer (the mouth of z3hc is shut), one low for the decorator (a leader touches a ledge).

The ticket's two points are on the map: the whole desert is drawn with full lines, with no part marked as out of reach (#283), and every number line stands clear, close to its own name (#92). The seven arrows of ruin-drop-arrows are there.

## Routes

- Kuftal Tunnel to Rabao, by I-4, I-5, J-6, K-6, K-5: open and clear, both mouths meet their dashes.
- Rabao to Korroloka Tunnel, by L-6, M-7, M-8: open and clear.
- Korroloka Tunnel to Eastern Altepa Desert (z3h0), by L-7, K-7: open; the arrow points at its own name.
- The central desert to the ruin of z3ha, by I-8, J-8, J-9: open.
- The central desert to Eastern Altepa Desert (z3h6), by H-9, G-9, H-10: open.
- The central desert to Scorchvale and the Oasis of Hubol, by G-9, G-10, F-11, E-11, E-9: open.
- Scorchvale to the high plateau and z3hc, by C-11, C-12, D-12: the cave is clear, but ledge-12 shuts the way from the ruin to the exit. Raised.
- z3hm by the hall and court to the ruins round it, by I-6, I-7, H-8, I-8: the dashed ways join at open mouths.
- z3he into its ruin, by G-5: open.
- The seven arrivals z3hg, z3hi, z3hk, z3ho, z3hq, z3hs, z3hu: each red arrow points into its trench. The leader of z3ho touches a ledge. Raised.
- The dead-end cave at F-12: no exit in the data, closed end; clear.

## Unsure

- **The west ends of three ruins** (E-6, G-9, C-10). The map draws them open, as the game map does and as trench-lips says. The data does not reach the trenches from there. I measured only the one at E-6: fallen beams of about 0.7 yalm and a rim of about 2 yalm lie round it. If nobody can walk in there, those ends would need a one-way arrow. Somebody should try it in the game.
- **One-way arrow on the high plateau.** It rests on the heights and the simulated walker's drops. Nobody has tried it in the game.
- **F006.** I do not know why compose narrows some trench ends and not others.

## Fine although the tools list them

- z3hk and z3hi: only the empty parts of their boxes touch the cliff or the grid line; the letters are clear.
- z3hq and z3hs: labels with an empty text, only for their leaders.
- z3he: the second line its leader crosses is the side of its own way.
- z3hk, z3hq and the oasis: their leaders end just past a fading way, or on the pond.
- Doors _3h1 to _3h5, _3h7 and _3h8 are pillars and blocks nobody goes through; _3h0 is open.
- Loose ends: ledges of Revelation Rock, slab lines, sides of the outer desert and open ends of ways.
- Drops without a line: I did not go through the long list one by one. The slopes of Revelation Rock and the small ledges in the sand make up what I saw of it.
- At the exit mouths the floor lies up to about 3 px off the dashes at zoom 16. It does not show at normal size, so I raised nothing.
""")
