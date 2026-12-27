import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
c['H-4']="Kuftal cape: the covered way's north side has no line from the cliff's end to the first dash, floor ends in a straight edge"
c['K-7']="way to Eastern Altepa Desert: its east side has a gap between cliff and dashes, floor pokes out"
c['M-8']="way to Korroloka Tunnel: the east cliff stops 15 px short of the dashes, floor spills out with a hard corner; arrow and name right"
c['D-11']="high plateau: ledge all round, cave mouth open, one-way arrow runs from high to low; the ruin's open end is cut off square"
d['summary']="The map follows the game map and the data well: cliffs, ruins, covered ways and names are all there and join. Both ponds are hidden under the floor, three exit mouths have a gap in their side, and some exits are hard to tell apart: one arrow ends at another exit's name, three have no arrow."
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f("cartographer","E-9/a3",[583,1159,636,1199],["floor-1"],"medium","missing","Both ponds are hidden under floor-1",
"The pond of the Oasis of Hubol does not show: its leader ends on bare sand. floor-1 lies over water.oasis; the water only shimmers through where the halo of a palm thins the floor. The same at the pond on Revelation Rock, water.rock-pond, box 887, 849 to 944, 891. The game map draws both green and the desert texture shows both. Right: floor-1 has a hole along each pond's outline, as the decorator's handoffs ponds-need-holes and rock-pond-needs-hole give them; the rock's pond ends at wall-143 where it touches it. Also in: G-7."),
f("cartographer","M-8/c1",[1668,964,1686,988],["wall-139","floor-126","wall-138","floor-125","wall-133","floor-123"],"medium","correctness","Cliff lines stop short of the dashed sides at three exit mouths",
"At the mouth to Korroloka Tunnel wall-139 ends at (1677, 969), but the dashes of the way's east side begin only near (1678, 985). Between them the floor runs out to (1682, 982) with a hard corner and no line. The same at the way to Eastern Altepa Desert (K-7/d3): wall-138 ends at (1456, 913), the dashes begin near (1453, 921), and floor pokes out between. And at Kuftal Tunnel (H-4/d4): wall-133 ends at (1068, 563), the north side's dashes begin near (1081, 559), and floor-123 ends in a straight upright edge at x 1068. Right: each cliff line runs on to where the dashed side begins, with the floor's edge on that line, as at the mouths to Rabao (1487, 649) and in the south (1041, 1300). The mouths stay open."),
f("decorator","K-8/d2",[1438,980,1480,1028],["exit.zone_line:z3h0","exit.zone_line:z3hk"],"medium","readability","The arrow to Eastern Altepa Desert ends at the name Quicksand Caves",
"The arrow of z3h0 ends at about (1475, 1024), some 20 px from the d of Quicksand, the name of z3hk. Its own name begins 70 px lower, at y 1095. A player reads this exit as Quicksand Caves. Right: the nearest name to the arrow's tip is Eastern Altepa Desert, and the arrow points at it, with the name of z3hk kept close to its own arrow at (1331, 968). The game map has this arrow pointing straight down."),
f("decorator","C-10/c1",[395,1188,414,1240],["exit.zone_line:z3ho","exit.zone_line:z3he"],"medium","readability","Three covered ways to Quicksand Caves have no arrow",
"The way of exit z3hq fades out at (404, 1192) with no arrow or name; its shared name, of z3ho, stands about 165 px lower and only z3ho has an arrow. The same at z3hs, ending at (849, 768), and z3hu, ending at (737, 881): they share the name of z3he, but its leader ends only in the way of z3he, and z3hu lies about 250 px from there. Nothing tells a player that these three lead out of the zone. Right (E-05): one name may serve all, but each way has its own arrow from its end, or a name or leader of its own. If the label format cannot give a shared name more than one arrow, say so in your reply. Also in: G-6, F-7."),
f("cartographer","J-6/b1",[1255,710,1274,730],["wall-137","wall-23"],"low","correctness","The cliff line runs into a thin spike",
"wall-137 goes out to a point at about (1269, 714) and doubles back, and wall-23 starts below it. The texture shows the outer ledge coming down from (1290, 708) by (1280, 712) to about (1262, 716), where it meets the ledge and the cliff; the game map has no spike either. Right: the ledge, the cliff and wall-23 meet in one point, with no spit of sand between them."),
f("compose","D-11/b3",[488,1426,504,1462],["wall-175","wall-176"],"low","design","The open end of the plateau ruin is cut off square",
"The two walls at the ruin's open north end, at (491, 1430) and (501, 1430), end square at full width. The open ends of the other trenches, such as at (692, 779) and (436, 1322), taper to a point (W-10)."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 125/0 Western Altepa Desert

All 68 cells were looked at. Six findings: four medium, two low.

What I am unsure of:

- **Arrows of shared names.** Exits z3hq, z3hs and z3hu share a name with another exit and have no arrow. The label format seems to have one arrow per label; it may need a change in compose.
- **One-way arrow on the high plateau.** The drop to Scorchvale rests on the cartographer's heights. The height picture is over its range there, and I did not confirm the drop myself. Nobody has tried it in the game.
- **Square wall ends at the plateau ruin.** The drawing has plain lines as at the other trenches, so I gave this to compose; I did not find the cause.
- **Arrow of exit z3hi.** Its shaft crosses the cliff line; its head is clear. The style guide speaks only of the head, so I raised nothing.

Fine although the tools list them:

- Loose ends: ledges and open mouths that taper, and covered ways that fade out.
- Doors: _3h1 to _3h8 are blocks nobody goes through; _3h0 is open.
- Drops at the ruins: the openings where covered ways pass under the sand, and small offsets along drawn trench walls.
- Label z3hk: only the empty corner of its box touches the cliff.
- Leader of z3he: the second line it crosses is the side of its own way.
""")
