import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
b={e['id']:e for e in h}
b['ledge-in-hall']['text']="The ledge across the hall is meant, though the game map leaves it out: the north part stands 4.7 yalms over the south part. Nobody gets to the south part: an unseen wall stands on the edge (ticket-2026-12-31). So ledge-t0d5c8 is whole and no red arrow belongs there."
b['arcade-bow']['text']="The bowed south wall is an open arcade, drawn as one line as on the game map. Its pillars and the ground outside are left out on purpose. It is part of the pale wall-t362f0.2, see pale-terrace."
b['pools-and-pillars']['text']="Three round pools on low square bases, centres (982, 1066), (1066, 1066) and (1024, 1092). The two free-standing round columns at (996, 1094) and (1052, 1094) are drawn as walls, wall-t73159 and wall-t38336 (F002): add none of your own there."
t={"id":"pale-terrace","for":["decorator","reviewer"],"applies_to":{"box":[960,1082,1088,1148]},"text":"The outer walls of the low terrace, wall-t362f0.2, are pale on purpose (data-unreached, ticket-2026-12-31, F-03): nobody gets there. They start at the corners (971, 1084) and (1077, 1084). The ledge, the walls of the hall and the floor keep their full colour. So do the two columns on the terrace, wall-t73159 and wall-t38336, as the remark names the outer walls only; whether the other maps of the zone have them pale cannot be seen from here."}
json.dump([t]+h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
