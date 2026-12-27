import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
c['G-11']="bend and long walkway right; joins closed, pale outline as on the game map"
c['H-11']="walkway round the pillar and the open shaft beside it (pit) right; north rim open to the pit as on the game map"
c['G-12']="only the edge of a pale outline"
c['H-12']="foot of the pale outline, as on the game map"
c['K-9']="U-shaped tunnel and pale outlines right; small jog where wall-22 meets wall-23 at b1"
c['J-7']="ledge-1 at the drop right; the arrow's tail lies past the bend, off the plank way, and its light border fades the lines"
d['summary']="The map follows the game map and the data closely: ways, halls, exits, pits and cavern outlines are all there and every way is open. One drop on the north walk of the east part has an arrow but no ledge. The rest is small: red arrows too long for the narrow decks, a few jogs and doubled lines."
F=lambda role,cell,box,ids,sev,cat,title,text:dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
F("cartographer","I-7/d4",[1208,954,1224,964],["ledge-1"],"medium","missing","The drop on the north walk at y 959 has no ledge",
"The walkway drops 4 yalms at y 959, from -16 in the south to -20 in the north. The height map steps there across the whole width and the game map draws a line across at about y 957, but the drawing has none, so the red arrow crosses nothing and the floor looks level (W-05). Right: a new built line from wall to wall, (1210,959) to (1222,959), drawn like ledge-1 (which stays as it is). The decorator's handoff ledge-missing-north-walk asks for the same. Also in: J-7."),
F("decorator","J-7/c1",[1180,840,1296,884],["one-way-mine-shaft","one-way-deck-ledge"],"low","correctness","Two one-way arrows start off the floor people come from",
"E-09: the tail starts on the level people come from. The tail of one-way-mine-shaft ends at about (1284,859), past the bend of the plank way and across its wall. The tail of one-way-deck-ledge ends at about (883,1082), south of the deck, whose floor ends at y 1075. Both fit if they slide along their way and still cross their edge: one-way-mine-shaft about 18 px west, one-way-deck-ledge about 10 px north. Also in: G-8."),
F("compose","I-8/d1",[1200,908,1236,1010],["one-way-north-walk","one-way-deck","one-way-mine-shaft","one-way-east-walk","one-way-deck-ledge"],"medium","readability","The one-way arrow is too long for narrow decks, and its light border fades walls and ledges",
"The stencil rm-one-way is about 96 px from tail to tip, on ways 12 px wide. On two decks it cannot fit: the tail of one-way-north-walk ends at about (1229,1005), between two walkways, and looks as if it came from the southern one; the tail of one-way-deck ends at about (864,1140), 26 px west of the deck's wall. The light border also lies over the lines: ledge-1, ledge-2 and the walls beside the arrows turn pale brown, like the lines of parts nobody can reach. Right: a shorter arrow for narrow ways, and the border under the wall lines or taking nothing from them. For the editors to decide. Also in: J-8, I-7, J-7, G-8, G-9, I-9, J-9."),
F("cartographer","F-6/b2",[760,738,770,750],["wall-32","wall-33","wall-22","wall-23"],"low","design","Small jogs where a built wall goes over into a natural one",
"At (764,743) wall-32 runs out to a point and wall-33 starts with a step back to (766,745), which shows as a small spike. At (1390,1116) wall-23 dips and wall-22 climbs back to (1391,1114), a small notch. The texture shows a smooth bend at both spots, and jogs this small are left out (W-07). Right: let each pair meet in one point on the smooth line of the bend, with the floor's edge along it. Also in: K-9."),
F("cartographer","D-11/b2",[482,1379,540,1387],["wall-3","wall-64"],"low","design","Doubled line between walkway and lower platform",
"wall-3 runs along the walkway at y 1382 and back along the platform at y 1384, and wall-64 does the same at y 1114 and y 1112. The two strokes run together into one bar about 5 px wide, heavier than every other wall. The same edge in F-10 is one line (ledge-5, ledge-6) and reads well. Right: one line on each side of the ramp, at the walkway's edge, with the platform's outline ending on it; the openings at the ramps, x 506 to 518 and x 1210 to 1222, stay. Also in: I-9, J-9."),
F("cartographer","L-9/c3",[1536,1124,1562,1173],["wall-17"],"low","design","South arm of the cross hall follows the clutter",
"wall-17 leans in to (1554,1150) and steps round crates at the south end, so the arm looks crooked. Height map and texture show a straight plank deck from x 1544 to 1557 with a wider part from about y 1143 to 1161, much like the north arm, and the game map draws it straight as well. Floor under crates is floor (F-05), and built walls run straight (W-07). Right: straight sides at x 1544 and 1557, the wider part to x 1538 and 1560, and a straight south end at about y 1171."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Newton Movalpolos (12/0)

The map is close to done. One fault sends it back: the drop at (1216,959) has no ledge.

Unsure of:

- **Arrow at ledge-3, (884,1046).** The data shows a drop of about 3 yalms but does not state that it works one way. I left the arrow as it is.
- **Size and light border of the one-way arrow.** The stencil is longer than two of the decks. This is a question for the editors, so it goes to compose.
- **pillar-2 and pillar-8** are only on the game map; the data has no rock there. I left them, since the game map draws them.
- **South arm of the cross hall (L-9).** The walkable floor is narrower there because of crates. I judged by the planks and the game map.

Looked at and fine: the doors listed as "no line" are the gates of the three round halls, which open onto the shafts, and the machines in their centres. The four loose ends are cavern outlines that end open on the game map too. The exits reported by reach are cut off by one-way drops, as the handoffs say.
""")
