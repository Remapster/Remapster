import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairs-as-original':
        e['id']='stairs-from-original'
        e['applies_to']={'box':[728,728,1320,1128]}
        e['text']="The stairs in the North, West and East Passage and the two braziers in the South Hall came with the original, 151/2, which changed on master. They stay as they came. They fit this map's floor; in 3D the steps of the North Passage south of its corner and west of (1060, 736), and both braziers, are there in this zone too. The brief lists no change at any of them."
    if e['id']=='drop-north-half-size':
        e['text']=e['text'].replace('New in r1: a one-way','A one-way')+" The head now lies over some of the stair lines stairs-north-7, which came from the original; both still read, so neither was changed. The light border on the side walls is F003, for compose, and still shows in this preview."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
