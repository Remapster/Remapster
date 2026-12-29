import json
new=[]
def f(m,role,box,ids,sev,cat,title,text):
    x=(box[0]+box[2])/2;y=(box[1]+box[3])/2
    c='ABCDEFGHIJKLMNO'[int((x-64)//128)]+'-'+str(int((y-64)//128)+1)
    new.append(dict(map=f'93/{m}',role=role,cell=c,box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
D='decorator';C='cartographer'
lift="It is the same covered lift tower on a plank platform that 93/1 and 93/2 draw and name (seen with mg view). "
f(14,D,[1062,949,1111,1027],['lift-north','lift-south'],'medium','missing','The two lifts have no "Elevator" label',
  lift+'Here both are drawn, but without a name, and with cross lines inside, so they read as carts or crates. E-10 asks for a plain platform with the label "Elevator", and Z-01 for one style on all maps. Right: both named as on 93/2 (type building), and the two cross lines inside each of lift-north and lift-south left out.')
f(10,D,[1062,945,1101,961],[],'medium','missing','The lift in the north-east of the hall is not drawn',
  lift+'It stands here with its ramps at about 1062-1101, 945-961 in the texture, and the map shows bare floor. Right: a plain platform with the label "Elevator" as on 93/2 (E-10, Z-01). The other platform, at 1035-1066, 1016-1033, carries an open crane and is no lift: it stays out, as on 93/1.')
f(18,D,[973,954,1013,970],[],'medium','missing','The lift in the north of the hall is not drawn',
  lift+'It stands here with its ramps at about 973-1013, 954-970 in the texture, and the map shows bare floor. Right: a plain platform with the label "Elevator" as on 93/2 (E-10, Z-01). The other platform, at 1012-1044, 1017-1033, carries an open crane and is no lift: it stays out, as on 93/1.')
f(1,D,[889,1062,1060,1112],['lift-platform','lift.elevator'],'low','design','The lift and its label are in another style than on 93/2',
  'The same kind of lift has a label of type door (small, pale italic) and a rm-s-decoration outline here, and labels of type building and rm-s-building outlines on 93/2. Z-01: one style for one kind of thing. Right: type building and rm-s-building here too, with the label placed anew for its larger size.')
led='The halls of this zone are built from the same pieces: at the middle of a side, a rock terrace lies in the bulge of the wall, and its edge falls about 2.5 yalms to the ground in front, all along and at both ends (height map). 93/14 and 93/18 draw it as one ledge from wall to wall. '
f(1,C,[794,982,938,1070],[],'medium','missing','The terraces along the hall have no ledge',
  led+'Here there is none, so the bulge reads as level floor. It is at the north (about 842-872, 982-994), the east (about 924-938, 1040-1062) and likewise at the west (about 796-806, 1036-1062). Right: a ledge at each drop (W-05), drawn as on 93/18 (Z-01).')
f(10,C,[1034,918,1080,1068],[],'medium','missing','The terraces along the hall have no ledge',
  led+'Here there is none, so the bulge reads as level floor. It is at the north (about 1034-1066, 918-930) and the south (about 1044-1078, 1054-1066). Right: a ledge at each drop (W-05), drawn as on 93/18 (Z-01).')
f(8,C,[1050,970,1066,1004],[],'medium','missing','The terrace at the east of the hall has no ledge',
  led+'Here there is none, so the bulge at the east, about 1052-1064, 972-1002, reads as level floor. Right: a ledge at the drop (W-05), drawn as on 93/18 (Z-01).')
f(2,C,[792,1110,938,1256],['ledge-1','ledge-2','ledge-3','ledge-4','ledge-5','ledge-6','ledge-7','ledge-8'],'low','correctness','The ledges of the terraces are open in the middle',
  led+'Here each is two short pieces with a gap between, as if there were a way up. In the north the ground falls from 27 to 24.5 yalms in that gap too (about 866-870, 1112-1118). Right: each pair is one ledge from wall to wall, as on 93/18 (Z-01).')
f(16,C,[1030,985,1130,1058],['ledge-1','ledge-2','ledge-3','ledge-4'],'low','correctness','The ledges of the terraces are loose pieces',
  led+'Here ledge-1 and ledge-2 end in the open, and ledge-3 and ledge-4, pieces of the lower step in front, float in the hall. Right: ledge-1 and ledge-2 run on to the wall, as on 93/18, and the lower step is left out as it is there (Z-01).')
f(12,C,[992,1050,1016,1068],['ledge-tfc332'],'low','correctness','The ledge of the terrace stops short of the wall',
  led+'Here ledge-tfc332 meets the wall at its east end and ends in the open in the west, where the ground falls from about 3 to 0.5 yalms as well. Right: it runs on to the wall in the west, about 984-990, 1062, as on 93/18 (Z-01).')
f(13,C,[1038,868,1057,876],['ledge-2'],'low','design','A loose piece of the lower step in front of the terrace',
  'ledge-1 is drawn as on 93/14 and 93/18. ledge-2, a short piece of the lower step in front, floats in the hall beside the rock column; the same step is on neither of those maps. Right: ledge-1 alone (Z-01).')
f(7,C,[930,936,1054,984],['floor-1'],'medium','missing','The four earth mounds in the hall have no floor',
  'The three great halls (93/3, 93/5, 93/7) are the same. The four long mounds between the ways to the lower doors, about 5 yalms high, are walkable in walkable.geojson on all three; 93/3 and 93/5 give them floor inside their ledges, and here they are bare paper, so they read as solid rock. Right: floor on all four, their ledges as they are (F-02, Z-01).')
f(7,C,[928,896,1056,937],['floor-10','floor-11','floor-12'],'low','design','The three ways under the deck of 93/6 are solid',
  'The deck of 93/6 lies over these three passages to 93/17, as that of 93/4 over the ones of 93/3, and the deck of 93/5 over its own. Both others draw the sides dashed there (E-02); here they are solid, by data-covered="no". Right: data-covered="yes" on floor-10, floor-11 and floor-12.')
ends='A passage that simply runs on through the cave has solid sides that fade out on most maps of this zone. '
f(15,C,[1022,908,1140,1316],['floor-2','floor-3','floor-4','floor-5'],'low','design','All four passages are dashed, on the other side solid',
  ends+'Here all four are dashed, by data-covered="yes", while 93/3 and 93/18 draw the same tunnels solid from their side. Dashes stand for something that lies over the way, and nothing but the cave does here. Right: data-covered="no" on the four (E-03, Z-01). Also in: H-7, I-8, I-9, H-10.')
f(16,C,[820,982,1192,1188],['floor-2','floor-3','floor-4','floor-5'],'low','design','All four passages are dashed, on the other side solid',
  ends+'Here all four are dashed, by data-covered="yes". 93/13 and 93/17 draw the ways in the east and south solid from their side. The one in the west (floor-2) comes out into the open hall of 93/3, past the deck of 93/4, and 93/12 draws its two ways into that hall solid. Right: data-covered="no" on the four (E-03, Z-01).')
f(11,C,[900,1022,1066,1188],['floor-2','floor-3'],'low','design','Both passages are dashed, on the other side solid',
  ends+'Here both are dashed, while 93/10 and 93/14 draw the same tunnels solid from their side. Right: data-covered="no" on both (E-03, Z-01).')
f(9,C,[1112,1152,1128,1186],['floor-3'],'low','design','The south passage is dashed, the other two solid',
  ends+'Here the one in the south is dashed, while 93/10 draws the same tunnel solid from its side, and the two other passages of this map are solid too. Right: data-covered="no" on it (E-03, Z-01).')
f(5,C,[1039,982,1052,1005],['wall-20','wall-21','floor-13'],'low','design','The way under the upper deck is in another style than on 93/3 and 93/7',
  'The two lower decks are joined by a short way under the upper one. 93/3 (wall-8, wall-9) and 93/7 (wall-6, wall-7) draw its sides as rm-s-wall on walls-hidden; here they are thin rm-s-trail lines on walls. Right: as on the other two (F-07, Z-01).')
f(6,C,[996,1030,1116,1046],['wall-2'],'low','design','The rock wall behind the deck is straight',
  'The decks of 93/4, 93/5 and 93/6 are the same. Behind each stands bare rock, uneven in the texture and on the game map. 93/4 (wall-2) and 93/5 draw it uneven, here it is a straight built wall. Right: an uneven rm-s-wall, as on 93/4 (M-03, Z-01). The straight edge of the deck, ledge-1, is right.')
f(3,'compose',[1600,170,1682,240],['title.levels'],'low','correctness','The level sign shows the middle level, on 93/5 and 93/7 the top one',
  'The sign beside the title has the middle one of three levels dark. 93/5 and 93/7 are the same hall, with its ground at 0, decks at about 12 to 20 and tunnels up to 24 yalms, and their signs show the top level. No other map of the zone has the middle one. Right: the same level on all three.')
d=dict(format='remapster-review-delta/1',summary='All 18 maps fit together: every listed passage between them is at the same place and open on both sides, and the hole on 93/2 lies over floor of 93/10. What does not fit is the drawing of things that come more than once: lifts are named on two maps, nameless on one and missing on two; the rock terraces of the halls have ledges on some maps and none on others; the mounds of the three great halls have floor on two only. The dashes at the passages differ as well.',new=new,changes=[])
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
for n in new: print(n['map'],n['role'],n['cell'],n['severity'],n['title'])
