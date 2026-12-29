import json
p='out/handoff.json'; h=json.load(open(p))
i=[e['id'] for e in h].index('gate-543')
h.insert(i+1,{"applies_to":{"box":[1000,660,1048,730]},"for":["decorator","reviewer"],"id":"passage-1024-703","meant":True,
"text":"The passage to 184/1 at (1024, 703) has no floor and no opening on purpose: it lies behind the gate _543 (remark behind-gate-543-stairs). The other passage, at (768, 1088), is open."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"fixed","text":"Agreed. wall-5 now runs from (1464, 1016) to a corner at (1428, 1044) and on to (1400, 1080), and the edge of floor-1 with it. The pillars are left out and both ends stay.","changed":["wall-5","floor-1"]}],open('out/replies.json','w'),indent=2)
