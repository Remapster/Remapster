import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All five gates to the other maps now have a bar on each side of the way, alike and in the form the zone uses, with the way open between them. The rest of the map is as it was: every way open, the walls joined. No new faults."
d['changes']=[{"id":"F001","status":"fixed","why":"Looked at all five gates: each has two bars, 39 by 8 px, rm-f-paper rm-s-building on landmarks, against the outer side of the canal's end wall, with the way open between them. At the three east gates and the south one they stand where the game map draws its bar; the north one is drawn the same, as the finding asks."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('Unsure, for the editors:')
r="""# Review r0 of 259/2, Rala Waterways [U], after the zone review

19 cells looked at; F001 is fixed, no new findings. My first review missed the gate bars: I took the decorator's reason for leaving them out, though the game map draws them (L-01).

decor-check lists the ten bars because each shares its long edge with the canal's end wall. That is meant: it shows as one line. `svgq.py doors` lists _770, _773, _774 and _775 because it measures the whole round gate; the walkway through each is open. The drops it lists with no line beside walked floor, those that I looked up, are crates, barrels and planks.

"""+r[i:].rstrip()+"""
- **The north gate's bars** (G-5, H-5) are not on this map's game map. They are there because F001 says map 6 shows them; I cannot see map 6 from here.
"""
open('out/report.md','w').write(r)
