import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map closely: caves, lagoon, islets, plank bridges and the wreck are all there and can be followed. One high rock on the islet at G-8 is missing; the rest are blemishes at the south-west beach and at two open ends over water."
d['new']=[
 {"role":"cartographer","cell":"G-8/d4","box":[922,1053,937,1067],"ids":["wall-5","floor-1"],"severity":"medium","category":"missing","title":"The high rock on the islet is not drawn",
  "text":"On the islet north of the plank bridge at (929, 1087) stands a steep rock, about 10 by 11 px, from (924, 1055) to (935, 1066). Its top is at 8 to 9.6 yalm, the islet round it at 2.5 to 4.5, so it is a drop of about 5 yalm on every side that nobody walks up (W-05). mg view from (929, 1082) to the north shows it straight ahead of the bridge. The map shows flat floor there. The other boulders of this map are drawn as closed outlines with paper inside; this one should be too, as a natural line. wall-tbd4ba in walls.svg traces only its east side; the height map of the atoll trim shows the whole foot. The islet's floor stays open all round it."},
 {"role":"cartographer","cell":"F-9/d3","box":[808,1150,828,1190],"ids":["floor-15"],"severity":"low","category":"correctness","title":"The beach that runs on to map 55/2 has a wall inside its shore",
  "text":"Past the data's edge at y 1152 the east side of floor-15 runs almost straight down from (810, 1152) to (814, 1184), so compose draws a dark wall there. The shore, coast-south, bows out to (825, 1174). Between the two lies a strip of bare paper up to 11 px wide. mg view with --of zone shows open beach up to the water there, with no wall in it, and the game map has one line only, the coast. The east edge of floor-15 should follow the coast from (810, 1152) by (820, 1160) and (825, 1174), so that beach and shore share one line."},
 {"role":"cartographer","cell":"F-9/d1","box":[796,1108,804,1117],"ids":["wall-2"],"severity":"low","category":"design","title":"wall-2 pokes past the coast line",
  "text":"The south end of wall-2 goes a few px past the line it joins and shows as a small knob on the land side at about (799, 1114). It should end on the coast line, with nothing past it (W-04)."},
 {"role":"compose","cell":"G-11/d3","box":[934,1412,960,1440],"ids":["floor-16","floor-14"],"severity":"low","category":"design","title":"The ways past the wreck and the east bridge end in a hard edge on the water",
  "text":"The floor past the stern fades to the paper colour, not to the water round it, so a pale square end stands on the water at (943, 1432). The way should fade out to nothing (E-02). Also in: I-9, at the end of the bridge near (1200, 1119)."}]
c=d['coverage']
c['G-7']="cave and pillars are right; the beach is pinched shut below the terrace at d4, as the cliff falls straight to the water there and the game map's lines touch too"
c['H-7']="shores follow the data; the terrace's ledge is closed, as its handoff says"
c['I-8']="cave, beach and shore follow the data; the plank bridge at b4 is open and joins the beach"
c['I-9']="three plank bridges are open, door _1jb is the east one; reach's spots at c1 and d1 are sea bed; the way east ends hard on the water"
c['F-9']="way to 55/2 fades out; the beach at d3 has a wall inside its shore; wall-2 pokes out at d1; reach's spot at d3 is sea bed"
c['G-9']="west shore and the plank bridge join well; reach's spot at c4 is sea bed"
c['H-10']="shore, inner rock and plank to the wreck are right; ledge-5 ends where the slope can be walked"
c['G-11']="the way past the stern leads to land on 55/2 but ends hard on the water; reach's spot at d2 is driftwood"
c['H-11']="decks, hatches and stairs are where the texture has them; ledge-7 stops at the mast's foot beside the stairs"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 55/6

One medium finding (the rock on the islet at G-8) and three low ones, one of them for compose.

What I am unsure of:

- **The beach below the terrace (G-7/d4, near (926, 944)).** The ledge and the shore touch, so the west and east beaches are not joined on foot. The height map shows a steep rock face down to the water there, and the lines of the game map touch too, so I left it. The data's walkable floor does go on across it; only a walk in the game settles it.
- **The west caves (D-8, E-7, E-8).** The game map of this map leaves them out. They are real floor, so they are right by the style guide; whether they belong on this map is a question of the cut.
- **The tops of the boulders.** The data counts them as floor. I agree with the cartographer that they look too steep to climb.
""")
