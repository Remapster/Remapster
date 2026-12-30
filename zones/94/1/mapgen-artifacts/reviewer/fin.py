import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three changed remarks are all in the map: the water has the greener pond colour, the name Blacktea River lies on the river, and the guild houses have pale lines and no walkway. The posts of the east gate now stand in one line with the closing wall. One new blemish, low, at the link between the two guild houses."
d['remarks']={"decorator:pond-green-water":"followed","decorator:river-name-on-water":"followed","decorator:guild-houses-unreached":"followed"}
d['coverage']['E-8']="east guild house pale as asked, no walkway, dot in the middle of the gold; the link's two ends show as double lines, raised as a low finding"
d['new']=[{"role":"decorator","cell":"E-8/a4","box":[586,1076,608,1098],"ids":["culinarians-link"],"severity":"low","category":"design","title":"The link's ends double the pale lines of the guild houses",
"text":"culinarians-link is a closed outline, and its two short ends lie along the sides of culinarians-west and culinarians-east. As all three now have lines at half opacity, the lines add up there: at (590, 1088) a dark double line shows, and the corners at (588, 1083), (593, 1096), (602, 1079) and (607, 1091) are dark spots, while the rest is evenly pale. Right is one pale line on each shared side. Keep the paper fill as it is, but draw as lines only the link's two long sides, from house to house, and end them on the houses' outlines (M-02). data-unreached stays on all three, and the two houses stay as they are. Also in: E-9."}]
d['changes']=[
{"id":"F008","status":"fixed","why":"the name now lies on the river at (1281, 1355), turned along it and clear of both banks, as the remark river-name-on-water asks; nothing stands on the bare paper south of the river any more"},
{"id":"F010","status":"fixed","why":"at zoom 12 both posts stand at x 1408 and share their ends with wall-107; the jog is gone. The middle piece is wider by about 0.25 px on each side, as the two classes differ in width; that is fine"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
