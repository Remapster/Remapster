import json
d=json.load(open('out/labels.json'))
d['labels']+=[
{"id":"teleport.beaucedine","type":"door","anchor":{"map":[1024,1158]},
 "label":{"text":"Beaucedine Glacier","offset":[8,44],"align":"center"},
 "note":"feedback:south-room-teleporter; below the room, 16 px from the platform, so without a leader (N-10); in one line, as the space beside the room is too narrow"},
{"id":"door.stone-gate","type":"door","anchor":{"map":[896,1008]},
 "label":{"text":"Stone Gate","offset":[-76,0],"align":"center"},
 "note":"feedback:stone-gate; west of the corridor at the height of the door, so without a leader (N-10)"}]
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
