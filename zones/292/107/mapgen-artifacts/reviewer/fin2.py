import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena is right and easy to read: one closed floor, grass inside and paving round it, with sixteen plinths on the rim. The sixteen slabs outside the rim now have pale lines, as the ticket asked, and nothing else got paler. No fault is left."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"All sixteen outer outlines named in the finding have data-unreached and are drawn at half opacity in map.svg, and no other shape has it. The blocks, the line between block and slab, and the rim keep their full strength; the slabs keep their floor colour."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
