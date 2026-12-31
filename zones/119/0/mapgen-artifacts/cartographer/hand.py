import json
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="road-banks":
        e["text"]=e["text"].replace("Open on purpose: both ends of each stretch, and the four rock bridges at (685, 750), (846, 687), (1198, 945) and (652, 1262), where people walk across above the road.","Open on purpose: both ends of each stretch. The four rock bridges are in road-rock-bridges.")
i=[e["id"] for e in h].index("road-banks")+1
h.insert(i,{"applies_to":{"box":[676,678,860,764]},"for":["decorator","reviewer"],"id":"road-rock-bridges","meant":True,
"text":"Four narrow rock bridges cross the sunken road (road-rock-bridges-edges): (685, 750), (846, 687), (1198, 945) and (652, 1262). Each has two solid edges across the road and two faint lines on walls-hidden for the road's sides below, ledge-52 to ledge-67. People cross on top from north to south, and the road runs on under each bridge, so draw it as going on there, under the bridge. svgq reach calls the road between the first two bridges an island (F-6), since it does not follow the road under them: that is no mistake."})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
