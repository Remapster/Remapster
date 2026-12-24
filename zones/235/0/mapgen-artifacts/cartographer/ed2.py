s=open('scratch/build.py').read()
for a,b,n in [('"505,1386 491,1395"','"518,1383 505,1386 491,1395"',1),('682,1315','682,1316',2),('707,1340','705,1339',2),('762,1286','760,1284',2)]:
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
open('scratch/build.py','w').write(s)
import json
B=lambda *b:{"box":list(b)}
D,R=["decorator"],["decorator","reviewer"]
h=[
("gold-buildings",R,"The game map fills all fourteen rooms' buildings and the auction house with gold, so by R-06 no room has an outline and no door gap shows. The floor runs on plain under them until the decorator adds the gold shapes. F001 and the shop outlines of older drawings do not apply any more.",B(620,540,1646,1416)),
("auction-hall",R,"Remark auction-hall: the hall behind the counter is floor joined to the auction house, from x 606 to the terrace. No counter is drawn; it is the decorator's. The remark goes before R-06, so the gold must not hide the hall. West of x 606 the data has no floor: that part is the solid back of the building, left as paper behind one wall.",B(550,947,704,1152)),
("round-shops",R,"The three round shops: the piece on floor-L1 is the whole roof level, with the terrace (height 16.4) in front and the round upper room behind it. The curved ledge is the terrace's front, over the street-level shop. The wall of each round room is left to its gold circle, about 27 px in radius at (784,1275), (730,1330) and (676,1385). The two dark slots beside each stair are drops to the river.",B(620,1220,816,1416)),
("wall-strips",R,"P14 and P15 of the brief are the tops of the auction house's front wall, not bars over a street: they are drawn as that wall. P18 to P20 are part of the three terraces.",B(626,957,713,1366)),
("double-wall",R,"The second line outside the north plaza is the outer side of the thick town wall, as on the game map. The band between the two lines is no floor. Its open ends at (908,525) and (986,525) belong at the two gold gate towers, and the end at (838,742) at the factory's base.",B(838,525,1171,742)),
("blocks",R,"Two outlined blocks without floor, as on the game map: south of the north plaza (902-1244, 666-717) and south of the Metalworks square (941-1210, 947-973).",B(902,666,1244,973)),
("kerb-walls",["reviewer"],"Four short free walls on Gold Street stand open on purpose; the game map draws each of them.",B(1302,1083,1463,1280)),
("truss-feet",D,"The bank line stops at the sides of the two feet of the southern pipe bridge, near (355,1064) and (370,1102). The feet have to fill the gaps.",B(326,1044,404,1118)),
("gate",D,"The West Gate's two towers, gold on the game map, stand near (518,1384) and (570,1430). The cliff behind is open where the road passes under it as a tunnel.",B(470,1340,612,1556)),
("mines-road",["reviewer"],"The T at the south end of Galkan Bridge lies past the zone line, so its floor is in context, but its edges are full walls because they are the river's edge.",B(1005,1466,1094,1592)),
("port-road",["reviewer"],"The road to Port Bastok is drawn to y 400, about as far as the game map draws it (E-02). F010 asked for more on an older drawing.",B(915,400,979,537)),
("stairs",D,"Stairs, left as plain floor. Auction house: three flights at (686,992), (695,1050), (686,1108). Firewater Circle: south steps (780-820, 1145-1157), sunken flight (915-928, 1022-1062). Crescent (846-984, 1178-1240). Round shops: (737,1286), (682,1342). North plaza: (966-992, 601-614), (917-928, 652-679), (1069-1082, 627-654), (1043-1069, 538-563), two steps at y 627-636, bridge head (928-966, 525-550), spiral (864-914, 704-742), then (928-979, 717-742). Metalworks square: (954-992, 909-947), (1133-1171, 717-755), (1133-1171, 909-947), (1038-1074, 755-768), (1038-1074, 896-909). Gold Street: (1107-1133, 1062-1088), (1107-1133, 1114-1140), (1492-1529, 1088-1126), (1313-1338, 1280-1305), (1190-1250, 1240-1280). Galkan Bridge: (1043-1069, 1216-1280), (1028-1071, 1344-1370).",B(686,525,1529,1370)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":b} for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Bastok Markets 235/0, cartographer, round r0

A new drawing of the whole map: street, squares, bridges, river banks and the cliff at the West Gate.

## Remark
- auction-hall: done. The hall behind the counter is floor joined to the auction house. No counter is drawn.

## On purpose
- No room outlines and no door gaps. The game map fills these buildings with gold, and R-06 leaves such a building to the decorator's gold shape. `svgq doors` therefore lists all 14 doors as having no line.
- Behind the hall (west of x 606) the data has no floor, so none is drawn.
- Jogs under 1.5 yalm in the Metalworks passage are straightened.
- Four short walls on Gold Street, the double town wall and two blocks without floor are drawn because the game map draws them.
- The kept findings about walls, drops and banks were followed while drawing. F010 is met only in part: the road to Port Bastok starts at y 400, because E-02 now ends it where the game map does. F001 is replaced by R-06.

## Unsure
- Whether R-06 also covers the street-level part of the three round shops. The game map has gold only on the round ends. I drew their terraces as an upper level, without the shops below.
- How the auction house's gold and the visible hall go together: the remark asks for floor where the game map has gold.
- The land lines behind the West Gate follow the game map more than the data.
- The drops check still lists places with no line. The ones I looked at are roofs, lamps, shop fronts and carts in the pictures; I read the 40 tallest, not the smaller ones.
''')
