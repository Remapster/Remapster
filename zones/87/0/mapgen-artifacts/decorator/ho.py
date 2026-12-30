import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='firewater-basin':
        e['applies_to']['box']=[768,1004,884,1120]
        e['text']="Remark firewater-basin-round: the green basin is a plain circle of 56 px radius, as on the game map. The data has bays and corners there and is a little smaller (about 50 px); the difference is meant. The small ring in the middle is the tower."
    if e['id']=='landmarks-over-walls':
        e['text']=e['text'].replace(" decor-check lists all of them."," So do the two blocks at the west end of trestle-west (remark trestle-west-blocks). decor-check lists all of them.")
        e['applies_to']['box']=[326,555,1205,1122]
h.append({"id":"trestle-block-size","for":["reviewer"],"applies_to":{"box":[326,1042,410,1122]},"text":"The two blocks trestle-west-block-north and -south follow remark trestle-west-blocks and the game map. The texture shows only a short thin plank at each place, not the whole block."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
