import json
p='out/review-delta.json'; d=json.load(open(p))
for n in d['new']:
    if 'La Theine' in n['title']:
        n['title']="the arrow to La Theine Plateau all but touches the cliff"
        n['text']="The west wing of the arrow's head, at about (790,1533), ends about 1 px from the ink of the cliff line wall-tfe6b5, so at normal size the two run together. Right: an arrow of up to 52 px, whose head is smaller (E-05), or one a few px farther east, so that both wings stand clear of the two cliffs. It stays in the corridor and starts at the zone line."
d['coverage']['F-12']="corridor to La Theine Plateau open; the arrow's head is about 1 px from the west cliff, see finding"
d['summary']=d['summary'].replace("an arrow head against a cliff","an arrow head too close to a cliff")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
