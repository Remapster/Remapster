import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='tunnel-mouth-open':
        e['text']="The mouth of the northeast tunnel has a ledge across it now (ledge-3, remark neck-steps), and no wall. The data flags a strip north of it as water, but the pictures show mossy ground in a dip and the game map shows no water: draw none."
new=[
 {"id":"neck-step-west","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1146,994,1186,1034]},
  "text":"ledge-2 runs from wall to wall across the way at I-8 on purpose (remark neck-steps). It works one way: people drop about 1.7 yalms from the west tunnel down east into the round chamber, and cannot get back up. It needs a red arrow pointing east (E-09), across the edge near (1165, 1007). The neck is only about 20 px wide, so a small one."},
 {"id":"neck-step-northeast","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1244,890,1290,924]},
  "text":"ledge-3 runs from wall to wall across the way at J-7 on purpose (remark neck-steps). It works one way: people drop about 1.6 yalms from the round chamber down north into the northeast tunnel, and cannot get back up. It needs a red arrow pointing north, a little east along the tunnel (E-09), across the edge near (1263, 909). The neck is only about 20 px wide, so a small one."},
 {"id":"one-way-through","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1126,576,1424,1034]},
  "text":"With both ledges the cave can be walked one way only: from the south exit by the round chamber to the exit to The Sanctuary of Zi'Tah. svgq.py reach therefore calls that exit not reachable and the round chamber an island. Both are meant: people drop in."}]
ids={e['id'] for e in new}
h=[e for e in h if e['id'] not in ids]+new
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
