import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-labels': e['text']=e['text'].replace(" The two ice columns are the cartographer's walls.","")
    if e['id']=='one-way-big-cave': e['applies_to']['box']=[1069,990,1181,1030]
h=[e for e in h if e['id']!='ice-pillars']+[{"id":"ice-pillars","for":["reviewer","cartographer"],"text":"The two ice pillars are landmarks now (F001), drawn along the foot of the ice in the texture, 21 to 22 px wide. They lie over wall-1 and wall-2, which follow the steep flank farther in and stay in the floorplan. The game map does not draw the pillars.","applies_to":{"box":[755,880,780,907]}}]
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Both pillars are landmarks now: paper inside, an outline as rm-s-building, 21 and 22 px wide, traced along the foot of the ice in the texture. They cover wall-1 and wall-2. The red arrow in the big cave went up 4 px to keep clear of the larger pillar. The drawings of maps 3, 9 and 10 are not in this folder, so the match with them is by the finding's description only.","changed":["ice-pillar-west","ice-pillar-big-cave","drop-big-cave"]}],open('out/replies.json','w'),indent=1)
