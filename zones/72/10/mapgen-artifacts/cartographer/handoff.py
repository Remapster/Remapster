import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='hall-ledge')
e['text']=("The line across the hall and round its round tongue is a ledge: a sheer drop of 4.5 to 4.9 yalm from the north part to the low terrace in the south, with no stairs or ramp. The game map does not show it. "
"Nobody gets down there: an unseen wall stands on the edge in both directions, and it was tried in the game on 2026-12-27. So the terrace is an island on purpose, and the ledge has no red arrow.")
h.insert(1,{"id":"terrace-pale","for":["decorator","reviewer"],"applies_to":{"box":[961,1084,1087,1146]},
"text":"The outer walls of the low terrace (wall-tc3dc1, wall-9, wall-t95597) are pale on purpose, data-unreached, by ticket-2026-12-31 (F-03, Z-01). The ledge, the walls of the hall, the floor and the two pillars keep their full strength, as the remark names the outer walls only. "
"At (971, 1086) and (1077, 1086) compose draws the top of each pale wall in full ink for about 2 px below the ledge: it squares the corner of the hall's wall there. The drawing has no such piece."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
