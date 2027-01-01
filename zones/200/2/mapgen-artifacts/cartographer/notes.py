import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='chamber-walls':
        e['text']+=" Remark corner-chambers-one-wall: behind the four small corner chambers the wall is now one line too, at y 958 and at y 1026, where two lines ran 7 px apart. Above and below these lines the upright walls stand 3 px apart (x 893 and 896, x 963 and 960), as in the data; that is no slip."
h.append({"id":"wall-beside-hole","for":["reviewer"],"text":"The corridor wall at x 922 is two pieces that meet at (922,962), wall-t372ed and wall-52, on purpose. As one piece, or with the joint at y 958, compose pulls its end at a slant to the hole wall-66 and shuts the doorway at (922,976). Keep the joint until compose is changed; see F001.","applies_to":{"box":[916,954,932,984]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
