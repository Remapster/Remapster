import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='ways-solid-again']
h.append({"id":"ways-solid-again","for":["reviewer","cartographer"],"text":"F004 was settled with dashed sides on all six ways past the passages. In the drawing I got, floor-2 (to 66/3), floor-3 (to 66/6) and floor-4 (to 66/5) have data-covered=\"no\", so their sides are solid; the other three are dashed. I cannot tell from here whether this is one of the changes made on master, which stay, or a slip. Please check.","applies_to":{"box":[856,732,1256,962]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
