import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='one-label-three-exits': e['text']=e['text'].replace('about 172 and 318 px','the road ends are about 190 and 275 px apart')
    if e['id']=='exit-arrow-directions': e['text']='The arrows of the three Wajaom Woodlands exits start at the open ends of their roads and point at the shared label, not west and east as on the game map. That of exit.zone_line:z1wc is steep, to pass clear of the round hall.'
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"Both arrows now start just past the middle of the open end of their road: z1wc at (972,762) beside floor-4, z1wi at (978,948) beside the new end of floor-5. Both point towards the shared name. That of z1wc runs more steeply than straight at the name, so that its shaft and head keep clear of the round hall. The name has not moved.","changed":["exit.zone_line:z1wc","exit.zone_line:z1wi"]}],open('out/replies.json','w'),indent=1)
