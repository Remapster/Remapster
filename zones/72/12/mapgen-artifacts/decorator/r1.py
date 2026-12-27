import json
json.dump([{"id":"F002","reply":"fixed","text":"One red arrow in each hall, in the stencil's own size, across the ledge beside the balcony: west of it in the north-west hall, south of it in the south-east hall, on the side away from the corner platform. Tail on the hall, head on the court, clear of walls, columns and platforms. The court is too shallow for the head with the anchor on the edge, so the arrow is slid back 16 and 15 px into the hall and crosses the edge about the middle of its shaft.","changed":["one-way-nw","one-way-se"]}],open("out/replies.json","w"),indent=1)
h=[e for e in json.load(open("out/handoff.json")) if e["id"]!="no-one-way-arrows"]
t="The one-way arrow's anchor is not on the ledge but %d px back in the hall, on purpose: with it on the edge the head would lie on the curved wall. The shaft still crosses the ledge."
h+=[{"id":"arrow-slid-back-nw","for":["reviewer"],"text":t%16,"applies_to":{"box":[845,838,870,938]}},{"id":"arrow-slid-back-se","for":["reviewer"],"text":t%15,"applies_to":{"box":[1110,1179,1209,1203]}}]
json.dump(h,open("out/handoff.json","w"),indent=1)
