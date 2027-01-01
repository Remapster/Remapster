import json
p='out/review-delta.json';d=json.load(open(p))
c=d['coverage']
c['J-11']="the way out fades to the west, clean"
c['K-11']="ledge-5 from wall to wall with its red arrow, the corner is closed"
c['G-9']+="; doors _051 and _054 stand 40 yalms and more above, so no gap is due"
c['K-10']+="; the 2.2 yalm step at (1357, 1294) is a narrow shelf at the wall's foot and needs no line"
c['K-9']+="; the 2.2 yalm step at (1363, 1170) is a narrow shelf at the wall's foot and needs no line"
d['summary']="The six ways to Bearclaw Pinnacle have their signs and the stray name Xarcabard is gone, and the four caves outside the west one are clean. In the west cave the tunnels now read as three storeys, as the remarks ask. One point of them is missing: the way past exit z05a still has the pale tone of the high tunnel, which compose has to change."
d['remarks']={
"cartographer:way-out-in-low-tunnel":"followed in part: the high wall goes round (880, 1102) without a gap and covered lines show the low tunnel, but the way past the exit is still pale; raised for compose",
"cartographer:low-west-tunnel-goes-on":"followed: the round end is gone, both sides run to the middle tunnel's edge, and covered lines show the way on wherever no wall above lies on it",
"cartographer:top-tunnel-over-middle":"followed: the high tunnel's sides run apart and end before the middle tunnel's walls begin, and dashes show its bend from the west"}
d['new']=[
{"role":"compose","cell":"G-8/b4","box":[875,1062,886,1104],"ids":["floor-16","floor-19"],"severity":"medium","category":"correctness",
"title":"The way past exit z05a has the tone of the wrong tunnel",
"text":"The way north to Bearclaw Pinnacle, floor-16 and the end of floor-19 between (880, 1062) and (880, 1100), is as pale as the high tunnel at (870, 1104). It belongs to the low tunnel: the exit lies at about 9 yalms, the high floor beside it at 82 to 88. The wall between them is closed, but the like tone still says that the high tunnel leads out here. The remark way-out-in-low-tunnel asks for the dark tone of the low tunnel, as at (848, 1125). heightmap.L0 has no height between y 1080 and 1096 there, and the nearest it has is the high floor's 82 to 85 at y 1104, so the tone seems to be taken from that. The cartographer reports that no change to the drawing helped (exit-z05a-tone). Right: the tone of about 9 yalms on both shapes north of the high wall, for instance from the height of the exit or from a height that can be set for a floor. Also in: G-9."},
{"role":"cartographer","cell":"G-9/a4","box":[836,1180,861,1189],"ids":["wall-49","wall-50"],"severity":"low","category":"design",
"title":"The high tunnel's two sides end blunt at its south mouth",
"text":"wall-50 ends at (839, 1186) and wall-49 at (858, 1186) at full width, with round ends. W-10 lets a wall that ends in the open taper to a point, and the same two walls do so at the west mouth, at (734, 1072). Here compose probably takes each end as meeting the dashes of wall-60 and wall-45, which run within 6 px of them. Right: both ends just over 6 px from those dashes, so that they taper. The sides still run apart and end before the middle tunnel's walls at 1195, as the remark top-tunnel-over-middle asks. If there is no room for that, leave them as they are."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"All six ways end at a sign now: z052 (1281, 1104), z054 (1360, 927), z056 (1072, 736), z058 (1104, 881), z05a (880, 1064) and z05c (1168, 928). One box at the top right names Bearclaw Pinnacle once, and no name or long arrow lies over a tunnel."},
{"id":"F002","status":"fixed","why":"The name Xarcabard and its arrow are gone from the finished map; the paper round (784, 1754) is empty."},
{"id":"F007","status":"open","why":"The tone still breaks off in a straight edge at x 746 at the west mouth and at y 1186 at the south mouth. It is a blemish only."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
