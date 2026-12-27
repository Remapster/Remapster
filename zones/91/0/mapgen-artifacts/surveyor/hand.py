import json
p="out/handoff.json"; h=json.load(open(p,encoding="utf-8"))
i=next(k for k,e in enumerate(h) if e["id"]=="ponds-no-water")
h[i]={"applies_to":{"box":[128,288,338,360]},"for":["cartographer","decorator","reviewer"],"id":"ponds-are-water",
"text":"All four dark ponds are water: the data marks them so (the table Water in the brief) and the game map draws all four. For the two small round ones the brief says 'no water: a filled shape'; that is wrong, they are ponds too. This replaces the earlier remark ponds-no-water, which said that the data has no water there."}
h.append({"for":["cartographer","decorator","reviewer"],"id":"sea-not-in-data",
"text":"The data has no sea, so neither trim shows any: the pictures are empty outside the land. That emptiness, and the stepped edge of the land, is where the data ends and is no shore. The coast and the sea, north and east of the land, can only come from the game map. No trim removed any of it."})
json.dump(h,open(p,"w",encoding="utf-8"),indent=2,ensure_ascii=False)
