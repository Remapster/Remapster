import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"cave-boulder","for":["cartographer"],"text":"The small closed line on the cave floor is a boulder standing there (mesh kn_roc_trp01), not a wall. The trim traces short lines too, since without them two stretches of tunnel wall near (250, 263) and (259, 263) were missing.","applies_to":{"box":[222,256,227,260]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("The cover passes:","`tracing.shortest_line_yalm` is 5 (default 8): it brings back two missing stretches of tunnel wall near (250, 263) and (259, 263), at the cost of one small line round a boulder on the cave floor.\n\nThe cover passes:")
open(p,'w').write(s)
