import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The water the ticket asks for is on the map: the northern chamber and the foot of the three drops are ponds with a light shore, their edges follow the data, and no wall crosses a way. The three red arrows are still there, at 0.65 of their size. Every way is open and nothing new is wrong; only the missing shadow at ledge-11 (F005, for compose) is left."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['changes']=[{"id":"F005","status":"open","why":"Looked at again: the mask rm-drops in map.svg is still 0 at all five points read on the low side of ledge-11, and about 50 to 110 along most of the other three ledges. It is for compose, and the line and red arrow still tell the drop."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes');j=r.index('## Unsure of')
routes=r[i:j].replace("Raised: no shadow at its foot.","Still no shadow at its foot (F005).")
new={
"- Passage to 176/1":" The pond at the foot of ledge-9 lies on this way; its shore is light, so it reads as water to wade, and a strip of floor stays free along its south-west side.",
"- Drop in H-8 to":" The landing is a pond now; the way north leaves from it with no wall across. The northern chamber is mostly pond, and the way in meets only its light shore.",
"- Drop in G-5 from":" The head of the arrow lies on the pond at the foot; floor stays free on the pond's north-west side, so the low tunnel goes on both ways."}
out=[]
for l in routes.split('\n'):
  for k,v in new.items():
    if l.startswith(k): l+=v; break
  out.append(l)
routes='\n'.join(out)
head="""# Review r0 of the regeneration run for the water, 176/2, Sea Serpent Grotto

All 27 drawn cells looked at. Both remarks `ticket-2026-12-31` are followed: the northern chamber (H-3, H-4) and the foot of the drops at G-5, H-8 and I-11 are filled as ponds, with the lighter shore line and no wall across a way. I compared the shores with the height maps, which leave the water out: edges and islets agree. The three red arrows are there, at 0.65 of their size. No new finding. F005 (no shadow at ledge-11, low, for `compose`) is still so; F001 to F004 are still fixed.

"""
tail="""## Unsure of

- **Two kinds of pond edge.** The old pool in G-7 keeps its darker thin edge, the four new ponds have the lighter shore line. I left it: S-04 asks for the lighter line where people cross the water, and nobody has to cross the pool.
- **The same look on 176/1 and 176/3.** This folder does not hold those maps, so I could not compare their ponds and arrows with these (Z-01).
- **mound-3 (H-3)** covers a few px of the shore, as it stands on the bank. `decor-check` names it; I take it as meant.
- **Six drops of 1.0 to 1.3 yalm** in the drops list, at the mounds and the pool's edge, have no line. I judged them by the list and their place, not by a close crop of each.
- **The shadow at ledge-11.** This map's height data stops at x 832 and y 832; whether compose can draw a shadow there is for the editors to say.
"""
open('out/report.md','w').write(head+routes+tail)
