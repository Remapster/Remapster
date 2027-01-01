import json
json.dump([{"id":"F004","reply":"fixed","text":"floor-3 is now rm-f-paper, like floor-2. Its shape, layer and data-covered are as they were. In the preview the edge at y 1498 is gone; only the dashed sides go on and fade.","changed":["floor-3"]}],open("out/replies.json","w"),indent=2)
p="out/handoff.json"; h=json.load(open(p))
e=next(x for x in h if x["id"]=="way-out-tunnel")
e["text"]+=" The short way past the zone line (floor-3) has the colour of the land too (E-08), so only its dashed sides show."
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
p="out/report.md"; s=open(p).read()
s=s.replace("There were no remarks and no open findings.","""This run is for a regeneration ticket. One shape changed; the rest of the drawing is as the last run left it.

## Remarks and findings
- ticket-2026-12-31 and F004: done. floor-3, the way past the exit, now has the colour of the land (rm-f-paper), like the covered way before it. Its shape, layer and data-covered are as they were. In the preview the edge at y 1498 is gone.
- F003 is for compose, so the fences are unchanged.""",1)
s=s.replace("## Drawn","## Drawn (in the earlier run)",1).replace("then a short faint piece.","then a short piece whose dashed sides fade.",1)
s=s.replace("The drops without a line that I looked at are props, tents and trees.","It also lists 10 short drops without a line, 1.0 to 1.5 yalm high. I did not look at them again in this run; the earlier run put the drops it looked at down to props, tents and trees.")
open(p,"w").write(s)
