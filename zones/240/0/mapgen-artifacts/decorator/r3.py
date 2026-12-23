import json
a=json.load(open('labels.json'));b=json.load(open('out/labels.json'))
k=lambda d:{x['id']:x for x in d['labels']}
A,B=k(a),k(b)
print('labels differ:',[(i,A.get(i),B.get(i)) for i in A.keys()|B.keys() if A.get(i)!=B.get(i)])
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id'] not in('river-bar','upper-river-bridge')]
h.insert(0,{"id":"upper-river-bridge","for":["reviewer"],"text":"Note upper-river-bridge: the upper bridge is the cartographer's plain bar on floor-L1. The river's water runs under it and shows above and below it, as on the game's map; no decor lies on it. The earlier hand-on river-bar, which called the bar left out, no longer holds. The line at y 633 is the waterfall's brink, not a second bridge; two waterfall stencils mark it.","applies_to":{"box":[1114,570,1190,680]}})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/notes.md','a').write("""

# Round 3

- Note upper-river-bridge: the cartographer's drawing now has the bridge (x 1114 to 1190, y 579 to 598). The river's water passes under it and shows on both sides, as on the game's map. The name Blacktea River ends at y 565, above the bridge. No shape or label had to change.
- The old hand-on river-bar, which said the bridge was left out, is replaced.
- No open findings. F001, F003, F004, F007 and F008 are untouched.
""")
