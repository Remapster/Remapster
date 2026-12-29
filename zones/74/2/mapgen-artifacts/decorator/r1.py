import json
H=["northwest-hall","northeast-hall","southwest-hall","southeast-hall"]
arrows=["one-way-southwest-east","one-way-southeast-east"]
json.dump([
{"id":"F001","reply":"fixed","text":"All five platforms are drawn to the sizes given: the four in the halls without posts, the one in the crossing with four posts at (1016 and 1032, 1016 and 1032), where the heights show them. I cannot see 74/5 from here, so I followed the finding's text.","changed":[f"{h}.{p}" for h in H+["crossing"] for p in("platform","disc")]+[f"crossing.pillar-{i}" for i in range(1,5)]},
{"id":"F002","reply":"fixed","text":"The sixteen wide columns are drawn as circles of r 6 at the places given; they lie on the ringed feet in the texture.","changed":[f"{h}.column-{i}" for h in H for i in range(1,5)]},
{"id":"F004","reply":"fixed","text":"Each south hall has a second arrow, the mirror image of the first, crossing the ledge at (932, 1212) and (1188, 1212). The two on the west side are unchanged.","changed":arrows}],
open("out/replies.json","w"),indent=1)
h=[e for e in json.load(open("out/handoff.json")) if e["id"]!="platforms-left-out"]
for e in h:
    if e["id"]=="one-way-terraces":
        e["text"]="Two red one-way arrows cross the edge from each southern hall down to its terrace, one on each side of the round end. The edge is a kerb 0.5 yalm high, low enough to walk over, then a fall of 5 yalms; no stairs or ramp lead back in the heights, in 3D or in the notes of the earlier roles. Whether players can really get back up, or are kept from dropping at all, is not settled by the data. If either is so, take all four arrows out, and look at 74/7 too, which has the same ledge."
        e["applies_to"]={"box":[840,1185,1210,1255]}
h.append({"id":"small-columns-left-out","for":["reviewer"],"text":"Only the four wide columns round each platform are drawn (F002). The slim shafts at the walls, in the corridors, at the corners of the hall platforms and on the terraces are left out: they are too small to read at this scale.","applies_to":{"box":[832,832,1216,1276]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
