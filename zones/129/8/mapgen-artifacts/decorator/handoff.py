import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='south-fissure-east-shelf']
h.append({"id":"shelf-and-hollow-no-arrow","for":["reviewer"],"applies_to":{"box":[1000,1172,1018,1204]},
"text":"The shelf (ledge-1) and the hollow (ledge-ta27d2) beside the south pit have no red arrow, on purpose. stops.geojson has no drop there, only unseen walls along parts of both edges that stop people both ways. Whether people can get in through the gaps between them is not known. They are also only about 10 px wide, too small for the head of an arrow with room round it (E-09)."})
h.append({"id":"boulder-outline","for":["cartographer","reviewer"],"applies_to":{"box":[1072,1076,1088,1090]},
"text":"To consider, not a certain mistake: the boulder at (1081, 1083) is about 11 by 10 px and 2 yalm high, and stands free on the chamber's floor. W-08 on the dungeon page (2026-12-30, newer than the last run) gives a free rock that people walk round a closed outline with bare paper inside, from about 10 px, also where the game map leaves it out. It is just over that size. I did not test whether people can walk over it, and drew nothing, as the floorplan is the cartographer's."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
