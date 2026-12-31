import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The drawing is sound: all six remarks are followed, every way is open and walls and coasts join. "
"The numbers of the Halvung signs do not all stand clear yet: those of z1p6 and z1p0 lie on a wall and on the coast. "
"The teleport to Aht Urhgan Whitegate has no name, and nothing shows the jump to the south islet.")
d['remarks']={
 "cartographer:south-islet-full":"followed: wall-106 and wall-107 are at full strength, lines and floor where they were",
 "cartographer:covered-way-step-c7":"followed: ledge-6 crosses the way at x 437, both dashed sides run on",
 "cartographer:covered-way-step-j8":"followed: ledge-7 crosses the way at x 1290, both dashed sides run on",
 "decorator:lebros-cavern-name":"followed: region type, one line, middle at (1488, 592), clear of the volcano and Zazalda Island, no arrow",
 "decorator:covered-way-arrow-c7":"followed: small red arrow across the step, pointing west; the slope of the mountain ends above it",
 "decorator:covered-way-arrow-j8":"followed: small red arrow across the step, pointing east and a little down"}
c=d['coverage']
c['G-8']="turret, ramp and rampart clear, the coast joins, wall-7 now narrows at its end; the number 1 of z1p6 comes in from G-7"
c['H-7']="canyon walls and covered ways join, hut-5 clear; the sign of z1p6 at (978, 956) covers a bend of the rampart wall wall-1; wall-9 ends square, see F007"
c['I-8']="rampart walks closed all round, gates marked with short pale lines; wall-10 and wall-11 narrow at their ends; the small closed piece reach names at (1130, 1056) is a pier of the gate in wall-14, which the heights show as cut rock"
d['new']=[n for n in d['new'] if n['role']=='decorator'][:1]+[
{"role":"compose","cell":"G-7/d4","box":[942,944,960,968],"ids":["sign.exit.zone_line:z1p6","sign.exit.zone_line:z1p0"],"severity":"medium","category":"readability",
 "title":"The map numbers of the signs z1p6 and z1p0 lie on a wall and on the coast",
 "text":"The number 1 of z1p6 at (950, 957) lies across the rampart wall wall-1 and over the walk behind it, and its glow pales the wall. The foot of the number 1 of z1p0 at (1665, 878) lies on the coast wall-112. The ticket asks for exactly this: each number clear of walls, close to its own sign; N-06 asks for 3 px. The other seven numbers stand clear. mapgen places these numbers (E-12), so the decorator cannot move them. Right: the number of z1p6 on the bare land above its sign, about (962, 922), and that of z1p0 about 8 px further east on the water, or on the land under its sign. Also in: G-8, M-7."},
{"role":"compose","cell":"H-7/a4","box":[960,936,994,976],"ids":["sign.exit.zone_line:z1p6","sign.exit.zone_line:z1p4","sign.exit.zone_line:z1pg"],"severity":"low","category":"design",
 "title":"Three entrance signs lie on walls",
 "text":"The sign of z1p6 at (978, 956) covers a bend of the rampart wall wall-1, so the rampart looks broken between (968, 942) and (976, 974). The lower end of the sign of z1p4 at (1147, 1137) covers a few px of the canyon wall wall-33, which then seems to stop there. The corner of the sign of z1pg at (545, 1281) touches the coast wall-89. The signs of z1pc and z1p8 stand about 1 px from a line, and their glow pales it. Right: each sign on bare land at the end of its way, a few px back or a little smaller where the land is narrow, with the wall running on beside it. Also in: H-8, I-9, D-10, D-6, F-10."},
{"role":"data","cell":"I-10/c4","box":[1136,1316,1166,1500],"severity":"medium","category":"missing",
 "title":"The jump from the south tip to the south islet is not shown",
 "text":"Remark south-islet-full says that the Engraved Tablet at (1152, 1327) carries players to the islet, at about (1150, 1492), and a second tablet brings them back; the way over needs the key item Silver Sea Salt. E-13 wants a thick red dashed line between two such places, and E-14 a key on the side that needs an item. map.svg has neither, so the islet is drawn as reached and nothing says how. compose draws both from zones/61/jumps.json; that file seems to be missing or to lack this pair. Right: the pair (1152, 1327) and (1150, 1492) in it, with the key at the north end. Also in: I-11, I-12."}]
d['changes']=[
 {"id":"F007","status":"open","why":"wall-7, wall-10 and wall-11 now narrow at their open ends; wall-8 at (984, 1012) and wall-9 at (1080, 951) are still cut off square. For compose, low."},
 {"id":"F012","status":"fixed","why":"the low ground outside ledge-5 now has its soft shadow, on the west and south sides where the heights fall from about 19 to 13 yalm"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['new'])); print(re.findall(r'\bart\b',open(p).read()))
