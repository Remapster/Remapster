import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is complete and reads well. The way to Outer Ra'Kaznar now leaves the west chamber at the carved front, with its name and arrow there, and the red arrows have the narrow bright glow. Nothing new was found; only the faint hooks at the exit ends (F004, low, compose) remain."
d["remarks"]={"cartographer:outer-rakaznar-opening":"followed","decorator:outer-rakaznar-exit-place":"followed"}
d["changes"]=[{"id":"F004","status":"open","why":"Unchanged: the faint hook at Yorcia Weald still runs from (1398,1151) some 7 px east into the open end, and one stands at Morimar Basalt Fields at about (1433,690)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes'); 
r="""# Review r0, map 273/1 Woh Gates

All 55 cells of this review looked at, and the whole map walked again. Nothing new was found. Both remarks on Outer Ra'Kaznar are followed: the west chamber is open at the carved front, a short covered way fades out to the south-west, the arrow starts just past it and the name stands by its tip. Nothing is left at the old place (429,993). The red arrows have the narrow, bright glow, the ledges fade in it, and the two-way arrow has the longer tail. F004 (faint hooks at the exit ends) stays open, low, for compose.

"""+r[a:]
old=[l for l in r.split('\n') if l.startswith("- Great cave to Outer Ra'Kaznar")][0]
r=r.replace(old,"- Great cave to Outer Ra'Kaznar, by G-7, G-8, F-8, E-7, D-8: the arrows lead through the maze into the west chamber, and the opening in its south-west corner reads as the exit.")
old=[l for l in r.split('\n') if l.startswith("- **Outer Ra'Kaznar (D-8)")][0]
r=r.replace(old,"- **Outer Ra'Kaznar (D-8).** Settled by the editors' remarks, so I judged the opening by them. The game map draws the chamber closed there, and the map does not show that the way is shut until the player has defeated Kumhau.")
open('out/report.md','w').write(r)
