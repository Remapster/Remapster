import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The islands and the floor of the central land fit the heights, the texture and the game map, and every closed join checked is right. "
 "What is wrong lies on the cliffs of the central land: at I-9 and at L-7 and L-8 the pale cliff lines break off in the open, where the game map and the heights carry them on. Two small blemishes besides.")
d['new']=[
 {"role":"cartographer","cell":"I-9/b1","box":[1092,1094,1146,1146],"ids":["wall-7","wall-8"],"severity":"medium","category":"missing",
  "title":"The cliff between wall-7 and wall-8 is not drawn",
  "text":"wall-7 ends in the open at (1113, 1099) and wall-8 at (1140, 1127). The cliff goes on between them: the height map falls from 15 yalm on the plateau to 0 on the low ground beside wall-21, for example 13.6 at (1144, 1118) and 0.1 at (1118, 1118). The game map draws both the top and the foot of the cliff here, as two lines side by side from north-west to south-east. Right would be: the top joins wall-7 and wall-8 in one pale line, by way of about (1118, 1103), (1132, 1109) and (1140, 1120), and a pale line at the foot runs from the corner of wall-4 at about (1096, 1100) by way of about (1106, 1108), (1116, 1112) and (1127, 1124) to wall-21 at about (1133, 1138). Take the exact course from the height map. The low ground between the foot and wall-21 stays without floor, as the game map leaves it unfilled."},
 {"role":"cartographer","cell":"L-8/a1","box":[1478,872,1536,982],"ids":["wall-8"],"severity":"medium","category":"missing",
  "title":"wall-8 breaks off, the cliff north of it has no lines",
  "text":"wall-8 ends in the open at (1484, 961), but neither the 3D nor the game map stops there. In the height map the edge of the plateau (15 yalm) goes on by way of about (1487, 946), (1494, 937) and (1512, 932) and then north along x 1512 to about (1510, 890). The game map draws this line up to about (1520, 885), left of wall-14. The foot of the cliff is missing too: from the head of floor-5 at (1484, 979) the ground rises from 0 to 5 yalm along about (1496, 970), (1500, 957) and (1518, 951), and the game map has a line for it. Right would be: wall-8 goes on to the north and tapers out near (1510, 888), and a pale line stands at the foot between wall-5 and wall-23. Also in: L-7."},
 {"role":"cartographer","cell":"G-9/d2","box":[928,1119,961,1152],"ids":["knoll-g9","wall-11"],"severity":"low","category":"design",
  "title":"The knoll at G-9 is drawn otherwise than the round rock beside it",
  "text":"knoll-g9 is a rock on the plateau (25 yalm on ground of 15) like the one inside wall-11, and the game map draws both alike. Here it is thinner and lighter, because it is in the decor. Right would be a closed pale wall (rm-s-wall, data-unreached) round its foot, as wall-11 is; the decorator then takes out knoll-g9, as its handoff knoll-g9 offers."},
 {"role":"cartographer","cell":"K-10/a1","box":[1356,1236,1366,1258],"ids":["wall-15","wall-16"],"severity":"low","category":"readability",
  "title":"wall-15 and wall-16 lie on each other",
  "text":"From y 1240 to 1256 the two pale lines overlap by about 1 to 2 px, so that a dark streak shows where they cover each other. In the texture the two pieces of land just touch there. Right would be one shared line along that stretch, or wall-16 about 4 px farther east there, so that both lines can be told apart."}]
c=d['coverage']
c['K-10']="south tip of floor-5 and island K-10 fit; wall-15 and wall-16 overlap in a dark streak: finding"
c['I-9']="the saddle between floor-4 and floor-5 is 15 yalm high, so closed is right; the cliff between wall-7 and wall-8 is missing: finding"
c['L-7']="wall-14 and wall-23 fit the coast; the cliff lines west of them, which the game map draws, are missing: finding"
c['L-11']="island K-10's south-east and the west side of wall-31 fit, clean"
c['M-11']="wall-31 follows the outer grass edge of its island, clean"
c['G-7']+="; the free north end of wall-7 at (926, 853) is fine, the game map draws no cliff top there"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
