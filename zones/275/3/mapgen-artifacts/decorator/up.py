import json
p="out/handoff.json"; h=json.load(open(p))
h=[e for e in h if e["id"]!="sunken-part-drop"]
for e in h:
    if e["id"]=="decor-empty":
        e["id"]="decor-nearly-empty"
        e["text"]=e["text"].replace("decor.svg and labels.json are empty on purpose.","decor.svg has only the one-way arrow of the north-east hall (F003), and labels.json is empty, on purpose.")
h.append({"id":"west-hall-no-arrows","for":["reviewer"],"text":"The two side ledges of the west hall are drops without a red arrow. The small arrow was tried on both: the floor above the edge is 7 to 15 px deep and the tail needs about 28 px, so it would cross the hall's wall (F003).","applies_to":{"box":[800,1226,870,1334]}})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
