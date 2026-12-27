import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='drop-without-arrow']
h.append({"id":"drop-arrow-shifted","for":["reviewer"],"text":"The one-way arrow (F001) crosses the ledge 16 px ahead of the stencil's anchor. With the anchor on the edge its tip would cross the outer arc. In its own size it only just fits between the hall's west wall and the arc.","applies_to":{"box":[1024,1043,1136,1083]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Added the stencil rm-one-way in its own size, pointing right, across the ledge south of the half-round balcony: tail on the hall, whole head on the court, clear of both platforms and the pillar. North of the balcony the platform is in the way. The arrow sits 16 px west of its usual anchor on the edge, because its tip would otherwise cross the outer arc.","changed":["one-way-hall-drop"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("# Decorator, map 72/8, r0\n\nNo findings and no feedback this round.\n","# Decorator, map 72/8, r1\n\nF001, fixed: a red one-way arrow at the drop from the hall to the lower east part, south of the balcony. It sits 16 px west of its usual anchor, so that its tip stays off the outer arc. No feedback.\n")
i=s.index("- Whether people can drop"); s=s[:i]+"- The arrow has little room at both ends, about 3 px to the walls. A smaller one would sit better, but the stencil keeps its own size.\n"
open(p,'w').write(s)
