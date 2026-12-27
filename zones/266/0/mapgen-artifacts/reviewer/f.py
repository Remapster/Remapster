import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['J-14']='foot of the strip closed; the data has walked floor on it; clean'
d['summary']=('The map follows the game map closely and its ways, camps, river and exits read well. One wall shuts a way that people can walk, '
 'from the west ledge up to the terrace by the river, and one unreached terrace piece in the north-east is cut short. The tone of the flat north plateau shows straight wedges.')
d['new']=[
{"role":"cartographer","cell":"E-6/a2","box":[588,694,618,775],"ids":["wall-37"],"severity":"high","category":"wrong",
 "title":"wall-37 shuts the way between the west ledge and the terrace by the river",
 "text":"The last piece of wall-37, from (601,738) to (612,739), crosses a way. A grassy spine about 8 px wide leads from the terrace in E-5 and F-6 south between the cliff of the ledge and the pit (wall-t3209c), and comes out on the ledge near (598,770). In walkable.geojson the terrace is piece 3; it touches piece 20 at (601,755) to (610,769), and piece 20 touches the ledge, piece 0. The heights fall from 49 yalms at (607,715) over 45 at (604,750) to 41 at (598,775), with single steps of 1 to 2 yalms, and mg view shows grass all the way. The game map has no line across here either. The handoff river-terraces, that no walkable floor joins this terrace to the rest, does not hold for the west one. Right: no line from (601,738) to (612,739), so that the way is open to the south; the side of wall-37 toward the ledge can run on along the rock to about (600,755) and end there."},
{"role":"cartographer","cell":"J-5/c2","box":[1250,586,1372,692],"ids":["wall-16","floor-9"],"severity":"medium","category":"missing",
 "title":"The terrace of wall-16 is closed too early; its south-east part to the river is missing",
 "text":"wall-16 and floor-9 draw a small closed mound. On the game map it is the north end of a terrace that runs on south-east to the west bank of the river. The heights agree: 40 yalms on the mound, a slope over about 48 at (1300,640), and 40 again at (1330,670) and (1350,680), with no cliff where wall-16 closes in the south. Right: leave wall-16 open to the south-east and take floor and pale lines on between the cliff of the plateau (wall-10) and the higher land in the north-east, down to the river's bank near (1360,690). Also in: K-5."},
{"role":"compose","cell":"I-7/b2","box":[930,650,1310,1040],"ids":["floor-3"],"severity":"medium","category":"wrong",
 "title":"Straight wedges of light and dark tone on the flat north plateau",
 "text":"The plateau is one floor piece, level at 19 to 20 yalms from (1000,760) to (1220,900), yet its tone changes along straight diagonals that start at the mountain: light in the north, west and east, dark in the south. It reads as a ridge that is not there. By H-01 the tone on flat floor is even. The cartographer's handoff plateau-tone names a likely cause: the height taken from the nearest reached floor. Right: one tone for the whole plateau, that of its own height. Also in: H-6, H-7, H-8, I-6, I-8, J-7."},
{"role":"cartographer","cell":"M-9/a4","box":[1552,1160,1650,1222],"ids":["wall-t50069"],"severity":"low","category":"missing",
 "title":"The closed hill south of the ramp is not drawn",
 "text":"The game map draws a closed oval hill between the ramp in M-9 and the ledge in L-10. The data has it: a flat top at about 60 yalms with a higher rock on it, near (1600,1190). Our map leaves bare paper there, open to the land outside, while the other unreached hills are floor with lines. Right: floor on the hill top, closed in the south-east with a pale line (F-03) from the bend of wall-t50069 near (1606,1229) to the wall of the east room near (1656,1209)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
