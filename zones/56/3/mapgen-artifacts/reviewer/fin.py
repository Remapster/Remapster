import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map shows every way of the game map with true shapes: all passages are open, both halls have their terraces, bridges and pits, and no wall closes a way. Only three blemishes are left: the terraces and the hall floor below them have nearly the same tone, the flights of the store decks have the colour of natural ground, and one deck nobody can reach is drawn at full strength."
d["new"]=[
{"role":"cartographer","cell":"G-8/b2","box":[832,964,962,1092],"ids":["floor-1"],"severity":"low","category":"readability",
"title":"The terraces and the hall floor below have nearly the same tone",
"text":"The terraces lie at about 14 to 16 yalm, the hall floor beside them at about 3 to 9, but both have nearly the same tone (H-01, H-02). Only the ledge and its shadow tell the upper way from the lower one. The tone runs from -44.67 to 75.33 yalm with the main floor at 15.33, so the 11 yalm between them hardly show. Right looks like this: the hall floor is visibly a step darker than the terraces and still lighter than the pits. Try a higher lowest point with ./mg tone 56/3 --lowest, look at both halls, and keep the main floor. Also in: F-8, H-8, I-7, I-8, J-7, J-8."},
{"role":"cartographer","cell":"H-10/b1","box":[1001,1240,1012,1248],"ids":["floor-4","floor-5","floor-6","floor-8"],"severity":"low","category":"design",
"title":"The flights up to the store decks have the colour of natural ground",
"text":"The texture shows wooden planks on the four flights, as on the decks, but floor-4, floor-5, floor-6 and floor-8 stop at the top step, so the flights lie on natural ground colour and a tone edge runs across the top of each (F-01: laid floor has its own colour). Right looks like this: each of these four floors goes on over its flight to the foot of the steps, at x 1002, 1047, 1066 and 1130, between y 1240 and 1248. The stair lines stay as they are. Also in: I-10."},
{"role":"cartographer","cell":"I-10/a2","box":[1095,1240,1111,1266],"ids":["ledge-t8a7b4"],"severity":"low","category":"design",
"title":"The deck without steps is drawn like one people can reach",
"text":"The west deck of the third store room lies at 19.3 yalm over ground at 15.2. Neither the texture nor the heights have steps to it; at (1105,1245) stand only crates. So nobody gets up, and its line should have half its opacity (F-03): data-unreached=\"1\" on ledge-t8a7b4. The floor stays as it is, and so does the room's own wall beside it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
