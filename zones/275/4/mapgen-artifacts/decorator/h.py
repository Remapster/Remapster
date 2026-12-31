import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='root-shape']
h.append({"applies_to":{"box":[1042,1172,1070,1200]},"for":["reviewer"],"id":"root-shape-out","text":"The decor has no root here any more, on purpose, by the remark old-root-shape-out: the older landmark shape (F005) is gone and no stencil stands in its place. The cartographer's closed line wall-13 with bare paper inside is the whole drawing of the root (W-08)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
