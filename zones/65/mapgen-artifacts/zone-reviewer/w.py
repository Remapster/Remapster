import json
def f(m,role,cell,box,ids,sev,cat,title,text):
    return dict(map=f"65/{m}",role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
new=[
f(2,"cartographer","I-6/c2",[1118,724,1172,748],["floor-1","wall-1"],"medium","missing","The way out at the west side is cut off square, with no short piece past it",
"The floor and both walls stop at x 1152 between y 730 and 742, in a straight edge. This is where the data ends and the way leads on. On 65/1 and 65/3 every such end has a short piece in `context` that fades out, as on 65/1 at (864, 736) and (928, 736). E-02 and E-03 ask for it. Right: a floor in `context` of at least 32 px going on west from (1152, 730) to (1152, 742), straight, as wide as the way. compose adds its walls and the fade. No name and no arrow (E-04)."),
f(3,"cartographer","F-6/b4",[690,774,740,836],["floor-4","floor-5"],"medium","correctness","The two west passages to 65/1 turn off at a slant",
"floor-5 runs from (736, 800) up to the north-west, 17 px higher at its end. floor-4 leans 5 px to the west. On 65/1 the same ways go on straight: from (608, 1184), which is (736, 800) here, due west, and from (576, 1216), which is (704, 832) here, due north. In the data both ways are straight at the edge too. So the two maps do not line up (E-01). Right: floor-5 as a straight piece due west, x 736 to 702, y 795 to 805; floor-4 due north, x 699 to 709, y 832 to 798. The two would then touch near (704, 800): floor-5 may be as short as 32 px and floor-4 32 px too, and if they still meet, that is where they meet on 65/1 as well."),
f(3,"cartographer","K-9/c3",[1334,1050,1418,1156],["floor-4","floor-5","floor-6","floor-7"],"low","design","The passages have solid sides here and dashed ones on 65/1",
"The passages between 65/1 and 65/3 are tunnels: `mg view` at (1408, 1165), looking north, shows the rock closing over the way. On 65/1 the sides past the edge are dashed, on 65/3 the same four are solid. E-02 has them dashed where rock lies over the way, and Z-01 wants one style for one kind of thing. Right: dashed here too; `data-covered=\"yes\"` on these four floors does it. Also in: F-6, F-7."),
f(3,"decorator","G-7/b4",[770,930,1175,1110],[],"medium","missing","The streams in both courts are not drawn, though 65/1 has them",
"The texture shows a dark, sunken stream with banks in each court, and the walkable floor has a gap along it. The west one runs from about (790, 1050) north by (790, 990) and (832, 950) to (865, 935), then south-east to (918, 978). The east one runs from about (1103, 975) south-east under the walkways to (1150, 1020), round the west side of the mound at (1130, 1060), and to (1170, 1105). 65/1 draws the same streams in its courts as water with a thin edge (`water.creek-f8-north`, `water.creek-i8-west` and others). Here there is plain floor, so a player takes the courts for dry and open, and the maps look like two hands (Z-01). Right: the two streams drawn as on 65/1, the same classes, along the banks in the texture, and under the walkways. The game map shows the streams on neither map; if they are to be left out for that reason, say so, as it then goes for 65/1 too."),
f(3,"cartographer","I-8/a1",[1104,948,1122,970],[],"medium","missing","The pair of small round huts at the doors _1tj and _1tk is missing",
"Two round huts stand at about (1115, 955) and (1112, 965): the texture shows them, `mg view` at (1112, 970) shows a hut on short legs with a door, and doors.md lists `_1tj` at (1113, 953) and `_1tk` at (1110, 963). 65/1 draws all seven of its pairs as small rooms, each open at its door (floor-17 to floor-30, `rm-s-room`). Here is plain floor. Right: two small round rooms drawn as on 65/1, each open at its door."),
f(3,"decorator","G-7/b3",[880,900,912,920],["house-north","house-south","house-west","house-east"],"medium","design","The four big huts are drawn otherwise than the same huts on 65/1",
"The huts built into the hillside round the courts look the same in the texture of both maps, and in 3D (here at (895, 985)) show a round front with a door under a wide roof. 65/1 draws each as a half circle about 40 px wide, outlined with `rm-s-building`, with a small ring for the dome (`house.f8`, `house-dome.f8`). Here each is a flat paper lens about 25 px wide with no outline of its own and no ring, and does not read as a hut. Z-01: one drawing for one landmark. Right: the drawing of 65/1 at all four, turned to its own side of the court. Also in: G-8, H-8, I-9."),
f(3,"decorator","I-8/c4",[1140,1044,1166,1071],["wall-tf2465"],"low","design","The rock on the mound is empty here and filled on 65/1",
"On the mound at the end of the walkway stands a tall rock overgrown with green. 65/1 has the same on two mounds and fills it with the rock colour and a few creases (`rock.i8`, `rock-crease.i8`, `rock.k9`). Here only the outline stands, with paper inside. Z-01. Right: the fill and creases of 65/1, inside wall-tf2465."),
]
json.dump({"format":"remapster-review-delta/1","summary":"65/1 and 65/3 meet at the right four places, all open on both, and no floor is missing or on two maps. 65/3 looks like another hand than 65/1: no streams, no small round huts, other big huts, and two passages at a slant. The way out of 65/2 is cut off with no short piece past it.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 65 (Mamook)

Seven findings: one on 65/2, six on 65/3. Five are medium, two low. None on 65/1.

## What fits

- The four passages between 65/1 and 65/3 are at the same places and open on both maps.
- The zone picture shows no floor missing from every map, and none on two maps but at the passages.
- The exit names are spelled alike. No place names are on the game maps.

## What I am unsure of

- **The streams.** The game map shows them on neither map, and S-01 ties water to the game map. 65/1 draws them all the same. I asked 65/3 to follow, as they are plain in the data and nobody walks there. An editor may rather want them off both.
- **Whether there is water in them.** The 3D view shows a dark, sunken bed with banks. I could not see a water surface for certain.
- **How 65/1 and 65/2 join.** passages.json has no passage between them. The cave behind door `_1t1` on 65/1 and the one behind `_1t0` on 65/2 have the same shape, so I take it for a warp there. This is a guess from the shapes, and I raised nothing on it.
- **The two open ends at the north of 65/1**, at (864, 736) and (928, 736). If the guess is right, the west one is a dead end on 65/2 (1142, 672). The data ends there, so E-01 has it open, and I left it. Their sides are solid while the other ends on 65/1 are dashed; I raised nothing on that.
""")
