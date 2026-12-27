import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map follows today's style guide: the five dark ends and the abbey's ditch are brown pits, gates and passages are open, ways are clear, and labels keep off all lines. "
 "One drop of 3 to 5 yalms east of the abbey still has no line. The rest is two low blemishes at the river.").replace("five dark ends","four dark hollows")
d['coverage']['I-8']="both bridges open at their ends, river filled up to their sides; the hollow and the rock bank at (1102, 1078) have no line"
d['coverage']['I-9']="river bends filled, banks behind wall-55 and wall-56 have floor; the rock bank east of the abbey runs in at the north-west corner without its line"
d['coverage']['D-8']="river bend and its low bank clean, the way south leaves the shore openly; the west end of wall-46 pokes a little past the shore"
d['coverage']['D-7']="the river's west end is open between its two shores, but cut off straight"
d['coverage']['H-5']="the river's north end is open at the data's edge as handed on, but cut off straight; bank behind wall-51 has its floor, name clear of lines"
d['new']=[
{"role":"cartographer","cell":"I-8/a4","box":[1094,1068,1118,1094],"ids":["floor-2"],"severity":"medium","category":"missing",
 "title":"the hollow and the rock bank east of the abbey have no line",
 "text":"East of the abbey the map shows one flat floor, but the ground there falls into a small hollow, open only to the west, with a boarded-up door in the rock face at its east end. The face drops from about 3 to 5 yalms down to -0.5 (measure.py profile 1096 1075.5 1112 1075.5; mg view at 1092,1075, yaw 90). From its south end a rock bank of about 1.3 to 2 yalms runs on, first south, then east (texture; mg view at 1090,1100, yaw 40, pitch -35, height 14). W-05 asks for a line at both. Right: one ledge round the hollow, about (1096, 1071), (1101, 1071), (1104, 1074), (1103, 1078), (1097, 1080), open to the west, and a second one that starts on it near (1102, 1079) and goes about (1102, 1082), (1104, 1086), (1105, 1090), (1109, 1092), (1115, 1091). The floor runs on on both sides, and the ground between the bank, the river and the pit wall-72 stays open. The door is not in the data's list of doors and needs no opening. Also in: I-9."},
{"role":"cartographer","cell":"D-8/c4","box":[526,1049,534,1057],"ids":["wall-46","wall-57","wall-tc5eb6"],"severity":"low","category":"design",
 "title":"three thin bank lines poke out past the shore wall",
 "text":"The end of a thin bank line shows as a small grey nub on the land side of the shore wall, at three places: wall-46 at (530, 1053), wall-57 at (1202, 1321) and wall-tc5eb6 at (1231, 1426). W-04: a line that meets another ends inside it. Each ends on a point of the shore wall, but the drawn wall is rounded there and passes inside that point. Right: end each of the three about 1 to 2 px earlier, on the water side. Also in: I-10, J-11."},
{"role":"compose","cell":"D-7/c4","box":[528,922,556,942],"ids":["water.river","wall-t4a2e4"],"severity":"low","category":"design",
 "title":"the river is cut off straight in the west and north, but fades in the south",
 "text":"The river's south end, near (1249, 1452), fades out softly, as all river ends do on the game map. Its west end at x 532 and its north end at x 960 stop at full colour in a straight edge. At the west end the shore wall-t4a2e4 also ends round and at full width at (532, 926), while the other shore tapers there, as W-10 asks. Right: all three ends fade alike, and both shores taper. Also in: H-5."}]
d['changes']=[
{"id":"F006","status":"fixed","why":"the bank behind wall-57 has its floor now, and the river's water ends at the line"},
{"id":"F002","status":"open","why":"nothing changed at the pillar; it still waits for the editors' word on the tongue of land"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
