import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The three new remarks are followed: the lower corridor runs on under the long stairs into the round room, the treads stand in the gaps of its dashes, and each side of both big channels has a small red arrow at a real gap in its kerb. The sunken floors of the round halls and the five ends of the canals are now ponds, as the data has water there. I found nothing new, and both older low findings are settled."
d['remarks']={"cartographer:corridor-under-stairs":"followed","decorator:treads-over-corridor":"followed","decorator:channel-drop-arrows":"followed"}
d['new']=[]
d['changes']=[
 {"id":"F005","status":"fixed","why":"the four sunken floors are ponds now, by W-12 and the brief's table of hollows with water, so there is no floor left that lacks a shadow"},
 {"id":"F009","status":"fixed","why":"the west tunnels, their round rooms, the west hall's channel and the round room at (928, 1248) are now darker than the walkways, like the north and south tunnels"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
