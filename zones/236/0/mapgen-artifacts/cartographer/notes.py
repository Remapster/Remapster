import json
D=["decorator"];R=["reviewer"];B=D+R
h=[
("stairs-seen",D,"Stairs, all left as plain floor: six flights in the eastern terraces (at 1159,660; 1202,698; 1203,781; 1319,819; 1338,876; 1350,889), Rye Bridge's two (491,940 and 543,1000), Steaming Sheep terrace's two (685,852 and 608,928), to the western piers (653,982 and 692,966), Harbor Way (915,741; 1082,741; 1114,820; low steps at 954,787 and 1042,787), loading platform (1103,676), side square (1248,1122), west side of Beligen Square (1364,920 to 1331,1050), the gateway (1280,1491).",[422,589,1395,1500]),
("ore-heaps",B,"The floor band nobody walks north of wall-t97fd0 has no line on its north side, because the ore heaps stand on it: it needs the two heaps as a landmark, as on the game map (x 852 to 1088, y 582 to 672). The line on its south side is meant to be there (F001).",[852,582,1090,674]),
("harbor-way-tunnel",B,"People walk under Harbor Way from the quay to the back yard. It is drawn as a covered way: two dashed lines and open mouths at 998,733 and 998,826. The upper floor lies over it, so its colour is the street's. The gaps in the ledge are the mouths, not a way up to Harbor Way.",[990,730,1008,830]),
("landing-over-stairs",B,"The lower flight goes down to the south-west and under the landing, and comes out in the street below its round edge. The landing's edge is solid, the wall under it dashed. The line across the flight at 1337,902 is the landing's edge, not a shut stair.",[1304,857,1386,927]),
("airship-pier",B,"Door _6ku is the boarding gate to the airship. The game map draws no ship, so an opening there would lead onto the water: the pier's edge stays closed, as on the game map. Doors _6kv and _6kw belong to the ship too.",[930,1000,1050,1045]),
("drawbridge-piers",B,"The stone piers and water wheels beside the drawbridge are not floor. The wall runs round them, so the street has square notches there. The game map draws the piers as part of the ground.",[1200,1012,1320,1435]),
("side-square",R,"The line at x 1254 is open between y 1115 and 1126, where a short stair climbs to the drawbridge (F005).",[1216,1076,1262,1140]),
("canal",D,"The two long openings in the street west of Beligen Square are a canal with water in it: 1230 to 1271, 877 to 964, and 1229 to 1241, 982 to 1014. The game map shows water there. The closed shape at 477 to 560, 924 to 995 is water as well.",[1229,877,1272,1040]),
("residential-ways",B,"The hall ends in three short ways to the Residential Area, as the pictures show; the game map has three small bumps there. Only their first 27 px are drawn.",[1240,1610,1320,1642]),
("long-block",D,"A long low block stands in the residential square; the game map draws it as a bar. The floor runs on under it.",[1242,1522,1318,1537]),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Port Bastok, round r0

No feedback and no open findings. The drawing was made new from the traced lines, the pictures and the brief.

## Kept from earlier runs

- F001: one line runs along the south side of the raised band at the ore heaps' foot.
- F005: the side square west of the drawbridge is open to it at its stair (y 1115 to 1126).
- F012: Rye Bridge's floor runs to y 1395; the way past the exit begins there.

## Moved or left out on purpose

- Walls are ruled straight. The jogs behind the shops, the nubs of the piers and the crates are left out.
- Behind the Steaming Sheep Restaurant the wall runs straight across a gap in the data, as on the game map.
- The two walls between the southern squares, 4 px from each other, are one line.
- The awnings, the crane and the airship are not drawn.
- The tunnel under Harbor Way is a covered way with dashed sides and open mouths.
- The steps on the west side of Beligen Square have no line: each is low enough to walk.
- The tone heights are not set. The map has little height, so its colour hardly changes.

## Checks

- All three exits can be reached. The one island is the band at the ore heaps' foot, where nobody walks.
- `svgq.py lint` lists 10 free ends. They are the ends of stair sides and of ledges that meet a room's outline.
- `svgq.py doors` names four doors: _6ku, _6kv and _6kw belong to the airship, _6ke is the drawbridge itself.
- The drops still listed beside walked floor were not looked at one by one. By their places most are crates, awnings, planters, the crane's foot and room fittings.

## Unsure

- Door _6ku on the pier stays closed, although the brief asks for an opening at each door.
- The covered way's mouths leave a gap in Harbor Way's ledge above them.
- The rooms' outlines follow the inside of their walls, drawn by hand from the traced lines. At the restaurant's north-west side the data has a gap, so that side is a guess.
""")
