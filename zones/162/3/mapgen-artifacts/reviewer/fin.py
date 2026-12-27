import json,re
p='out/review-delta.json';d=json.load(open(p))
d['coverage']["J-9"]="only the tips of the south-east hall's east sealed end, see the finding on the tips"
d['summary']="The five daises and the nine sealed corridor ends are drawn, at the right places, and the halls stay closed in front of the ends. Nothing else changed: the ways, ledges and passages are as in the last review. What is left is for the editors: no one-way arrow that fits the narrow aisles, and the square tips of the short pale walls."
ids=re.findall(r'id="(wall-t\w+)"',open('drawing.svg').read())
d['new']=[{"role":"compose","cell":"H-7/c1","box":[1020,854,1048,874],"ids":ids,"severity":"low","category":"design","title":"The pale walls of the sealed ends are cut off square",
"text":"The two side walls of each of the nine sealed corridor ends stop in the open with a square tip, about 1.5 px past their floor. W-10 has a wall line that ends in the open taper to a point. The cartographer drew plain lines, as W-10 asks, so the taper is for compose; the lines are 22 px long, shorter than the 28 px it tapers, which may be why there is none (not verified). Right: a taper over a part of such a short line, at its outer end only; the end at the hall keeps its full width. Also in: I-6, I-7, I-8, F-9, G-9, I-9, J-9, G-10, H-10, I-10."}]
d['changes']=[
{"id":"F001","status":"open","why":"Still no arrow at the four ledges, and the stencil is still too large for aisles 24 px wide. It waits for the editors: a smaller arrow, or a word that such ledges go without one."},
{"id":"F002","status":"fixed","why":"Five circles, r 7, rm-s-decoration, stand on the five daises of the height map and keep clear of every ledge and wall. I cannot see map 4 here, so the match with it goes by the finding's text."},
{"id":"F003","status":"fixed","why":"All nine ends have their floor and two paler side walls at the places the finding names, and the hall walls run unbroken in front of them. Their square tips are a new finding for compose."}]
json.dump(d,open(p,'w'),indent=1);print(len(ids))
