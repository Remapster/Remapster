import json
p='out/handoff.json'; h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='ponds-from-data':
        h[i]={"applies_to":{"box":[791,855,1129,1321]},"for":["reviewer"],"id":"no-water",
        "text":"By the remark canal-is-dry: this map has no water, so the thirteen ponds of the last run are taken out, in the two round halls and at the ends of the channels. That remark goes before W-12 and the brief's table of hollows with water. This replaces ponds-from-data."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
