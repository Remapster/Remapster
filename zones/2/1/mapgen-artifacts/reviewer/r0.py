import json,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out','review-delta.json')
d=json.load(open(p,encoding='utf-8'))
d['summary']="The river now follows the game map from H-5 to L-12: its two arms join at K-11 and it runs on to L-12, with no steps in the shores and no strips on the east bank. The landings keep the data's shapes and join the new shores without a gap. Only a tiny loop where two lines meet at I-9 is left, a blemish."
d['remarks']={"cartographer:river-course":"followed","cartographer:east-bank-strips":"followed","decorator:river-course-water":"followed"}
d['new']=[{"role":"cartographer","cell":"I-9/b4","box":[1130,1180,1144,1200],"ids":["wall-8","wall-26","floor-5"],"severity":"low","category":"design",
"title":"A tiny loop where the river's shore meets the landing",
"text":"At (1135,1184) wall-8 ends on wall-26, which turns back there in a narrow hook: (1137,1193), (1134,1190), (1135,1184), (1139,1187), (1139,1192). The two sides lie only about 4 px apart, so on the finished map they close to a small eyelet with a sliver of floor in it. The game map has a plain corner there (W-07, M-02). Right: wall-26 comes up to one simple corner at about (1138,1193) and goes on from there to (1148,1200), and wall-8 ends on that corner, with floor-5 and the water following the lines. Only this corner changes; the rest of both lines is right."}]
d['changes']=[]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
