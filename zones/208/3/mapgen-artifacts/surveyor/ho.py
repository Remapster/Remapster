import json
cr=["cartographer","reviewer"]; al=["cartographer","decorator","reviewer"]
def e(i,f,b,t): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
P=[(176,208),(176,240),(176,272),(176,304),(176,336),(208,272),(240,272)]
H=[
e("two-floors-k6",cr,[343,182,368,198],"Two floors lie one over the other here. Trim caves shows the upper cave (floor about -7 to 2 yalms), trim lower-tunnel the west end of the tunnel under it (about -22 to -16). The tunnel is on level 0 in the data and the cave floor round the hole on level 1. The tunnel's walls west of about u 364 run under the cave, so they belong on walls-hidden. The upper cave has no way on to the east: it only joins the tunnel through the hole."),
e("sinkhole",al,[344.6,184.6,354.2,194.2],"The white round hole in the picture of trim caves is a real sinkhole, about 9.5 map units wide, and no missing data. The game closes it with a trap door (_5sn, at -7.5 yalms) that has no picture of its own, so no trim can show its 57 square map units of floor. The style guide has a trap floor as plain floor: the cave's floor goes on across it. The ring and the small loop in it in the wall lines come from the hole. People drop about 15 yalms into the tunnel below."),
e("tunnel-not-on-game-map",al,[343,111,454,200],"The game map leaves out the whole lower tunnel, but the data says people reach it, and it leads to the exit z5se to Western Altepa Desert at (435, 128). It is real floor and is to be drawn. The floor runs on past the exit line, west and then north, to the edge of the data at (415, 112)."),
e("exit-corridor",al,[304,252,324,324],"The game map fades this corridor out near v 285, with the arrow to Western Altepa Desert. The exit line z5s4 is at (320, 292). The data has more floor behind it, north and then west to a straight edge at (304, 262), where the data ends: an open end, no wall. The cover counts that floor, so the trim shows it."),
e("pillars",cr,[156,187,260,356],"Seven solid square pillars stand in the big hall, from floor to ceiling. The wall lines miss them, but for one dashed stroke at the first, and the floor data runs on under them. The game map does not draw them. Each is 9 by 9 map units, centred at "+", ".join(map(str,P))+". The faint squares in the picture of trim caves are their edges."),
e("passage-west",cr,[144,347,157,357],"The straight end at u 144 is the passage to map 8 (px 576, 1408): open, no wall."),
e("dead-end-d9",cr,[133,283,157,293],"This short corridor ends at rock and boulders. It is closed, as on the game map, and no passage. The wall lines have no line at its rounded end."),
e("doors",cr,[154,220,198,324],"The two side halls join the big hall through door openings 4.4 yalms wide, at (155, 224) and (197, 320). The game map draws them as wide as the corridor."),
e("cornices",cr,[91,183,297,358],"The thin strips of level 1 at 5.8 to 6.5 yalms along the hall walls and round the pillars are tops of cornices, not floor; trim caves marks them so. The same strips go on along the climbing corridor, east of u 272, at about 10, 14 and 18 to 22 yalms. They are not marked there, but are no floor either: draw none of them, also where the brief lists them as crossing the floor (P224, P99, P98)."),
e("removed-shapes",["reviewer"],[91,111,454,358],"The trims remove no shape the game map draws, only ceilings and, in each trim, the other of the two floors at K-6."),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, map 208/3 (Quicksand Caves), r0

## Trims

- **caves**: the halls, corridors and the upper cave, as the game map draws them. One cut at 3 yalms over the floor takes the ceilings away. The lower tunnel is removed, because beside the cave it looked like a way on.
- **lower-tunnel**: the tunnel from under the sinkhole at K-6 to the second exit to Western Altepa Desert. It needs its own trim: its west end lies about 15 yalms under the upper cave. The game map does not draw it.

The cover passes: caves 99.4 %, lower-tunnel 98.7 %, all floor 98.5 %.

## Not floor

The tops of the wall cornices in the halls, 6 yalms up (413 square map units), are marked as not floor. Without that, all floor stood at 97.0 % and the cover failed. I looked at them in 3D: narrow mouldings on the walls and pillars.

## Floor no picture shows

57 square map units in the sinkhole at K-6. The trap door there has no picture of its own, so the trim shows a round hole. The other six places on the list are the cornices.

## Remarks and findings

None in this round.

## Unsure

- The sinkhole: the style guide has a trap floor as plain floor, and so I told the cartographer. An editor may want the hole marked, since it is the only way from the cave to the tunnel.
- The seven pillars in the big hall: solid in the 3D view, but not on the game map, and almost missing in the wall lines. I gave their places in the handoff.
- The corridor behind the exit at J-9 goes on well past the exit line. The game map fades it out there. How much of it to draw is for the cartographer.
""")
