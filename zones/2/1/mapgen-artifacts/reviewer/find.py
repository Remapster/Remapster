import json,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out','review-delta.json')
d=json.load(open(p,encoding='utf-8'))
c=d['coverage']
c['L-11']="end of the south-east bank and the back edge of island-south, lines join"
c['K-10']="inner rock of island-south right; its north arm is cut off flat in d4 at the data's cut, raised as low"
d['summary']="The landings, tunnels, mouths and shores follow the data, and both exits and all names of the game map are there. The one clear fault is the river's way on to 2/2 in the north, which stops well short of the game map. The rest are blemishes."
d['new']=[
{"role":"decorator","cell":"H-4/b4","box":[880,470,1140,612],"ids":["water.river"],"severity":"medium","category":"missing",
"title":"The river to 2/2 stops about 95 px short of the game map",
"text":"The river is the passage to map 2/2 (brief: 152 yalm wide at (1072,608)). The game map draws it on to the north-west, up to about y 480. Here water.river goes straight north past the cut and is gone at y 575, so the way on looks shorter and points the wrong way. The way past a passage is drawn as far as the game map draws it (E-02). The game has the river there: mg view with --of zone at 1010,600 shows it running on north-west, with a bank on both sides. Right: lead water.river on to about y 480 along that river and let it fade there. Read off that view, so roughly: west shore (971,575), (937,500), (930,480), east shore (1099,575), (1038,500), (1009,480). The game map has it some 45 px farther west at the top; the data's place counts (M-03). Give both shores past the cut their line (S-04). Also in: H-5, I-5."},
{"role":"cartographer","cell":"K-10/d4","box":[1456,1296,1476,1320],"ids":["wall-32","floor-12"],"severity":"low","category":"design",
"title":"The north arm of island-south is cut off flat",
"text":"floor-12 ends at y 1312 between x 1460 and 1472 in a hard straight edge with no line, so darker ground stops square against the paper. The straight edge is where the data stops, not a shore. The game map draws the island closed there, with its shore running on. Right: bring the two ends of wall-32 at (1460,1312) and (1472,1312) together in a short rounded tip a few px south, with floor-12 up to it. That leaves the river beside it as it is."},
{"role":"decorator","cell":"H-8/a4","box":[936,1062,988,1115],"ids":[],"severity":"low","category":"missing",
"title":"The two islets in Newtpool have no mark",
"text":"The game map marks both islets, near (978,1071) and (945,1105), with the same small arcs as the three knolls on the landings. The knolls have a rock here, the islets are bare ground (L-01). Right: a rock on each, as on the knolls. If the rock in its own size (L-06) hides the islet's outline, leaving them bare is fine: say so in the reply. Also in: G-9."},
{"role":"data","cell":"D-7","box":[595,852,1656,947],"ids":["water.newtpool","water.emfea-waterway"],"severity":"low","category":"readability",
"title":"Two water names stand far from their water",
"text":"Newtpool at (648,930) and Emfea Waterway at (1560,865) stand where water-names.json puts them. Their water lies some 300 px and 400 px away: the pool round (944,1054) and the river arm round (1190,1020). The game map links each name to its water with a leader; here there is none, as N-08 asks. A player cannot tell which water is meant, and Newtpool reads as the name of the landing or the tunnels beside it. For the editors: either give the two names a place at their water, or allow them a leader on this map."}]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
