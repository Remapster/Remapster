import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='houses':
        e['text']="The four stilt houses at (896,900), (896,1016), (1064,992) and (1152,1144) are shut, and nobody enters them. The cartographer's four short front walls (wall-36, wall-37, wall-53, wall-54) are taken out, as remark hut-fronts-once and finding F012 ask: each front is now only the decorator's own house outline. In the drawing alone, without the decor, the floor of each house therefore lies open to the terrace. This is meant: the houses' paper fill has to cover it. The game map shows only the bulge of the court wall."
d=[e for e in d if e['id'] not in('house-south','house-east-court-west','house-east-court-south')]
d.append({"id":"passages-solid-sides","for":["decorator","reviewer"],"applies_to":{"box":[696,790,1418,1156]},
 "text":"The four ways past the passages (floor-4, floor-5, floor-6, floor-7) have data-covered=\"no\", so their sides are solid. This was changed on master and stays. It fits the rule for caves of 2026-12-30 (W-06, Korroloka Tunnel) and replaces the dashed sides of F005."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F012","reply":"fixed","text":"wall-36, wall-37, wall-53 and wall-54 are gone. The court walls wall-21, wall-11, wall-13 and wall-15, the ledges and the floor are unchanged. My preview has no decor in it, so I have not seen the four fronts with the houses on them.","changed":["wall-36","wall-37","wall-53","wall-54"]}],open('out/replies.json','w'),indent=2)
