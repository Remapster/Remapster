import json
json.dump([{"id":"F001","reply":"fixed","text":"The outline is now one closed shape round the whole foot of the ice, x 785 to 813 and y 883 to 909, with paper inside. On its north-east side it shares the line of wall-teafcc from (801, 887) by (807, 894) to (812, 894), so no strip of floor is left between ice and wall. decor-check therefore reports 16.5 px of its fill on that wall; this is meant, and the wall shows whole in the preview.","changed":["frozen-waterfall"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='waterfall-on-wall']+[{"id":"waterfall-on-wall","for":["reviewer"],"text":"decor-check reports the fill of frozen-waterfall on wall-teafcc for 16.5 px. This is meant: the ice stands against the cave wall there and the two share one line (F001). The wall is not hidden.","applies_to":{"box":[784,882,814,910]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md';s=open(p).read()
a=" The waterfall is a little smaller than in the data on its north-east side, to keep clear of the wall."
assert a in s
s=s.replace(a," The waterfall meets the cave wall on its north-east side.").replace("round r0\n\nThere were no remarks and no findings.","round r1\n\nThere were no remarks. One finding, F001: fixed. The frozen waterfall now has its whole foot, up to the cave wall. `decor-check` reports its fill on that wall; this is meant, as the two share one line there.")
open(p,'w').write(s)
