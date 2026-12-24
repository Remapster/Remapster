import json
s=open('scratch/build.py').read()
assert "(x,804),(x,800)])))" in s
s=s.replace("(x,804),(x,800)])))","(x,804),(x,800 if x==892 else 801)])))")
open('scratch/build.py','w').write(s)
old=["wall-ta73a7","wall-tc1cb1","wall-tde557","wall-t2badd","wall-7","wall-t16bda","wall-t96a19","wall-t340b9","wall-t06b4d","wall-td6b46","wall-td1427","wall-t60dc9","wall-t3d1ff","wall-t47179","wall-14","wall-t8571f"]
json.dump([{"id":"F003","reply":"fixed","text":"All eight gates now have a short pier on each side (wall-19 to wall-34), on walls-hidden like the corridor's sides, at y 804, 988, 1060 and 1244. They leave 14 px open, the width of the doors; svgq doors reports all eight open. Each pier is a small corner that also carries the first 4 px of the corridor's side, and the side line goes on 4 px past it. Drawn as a stub on the full side line, the half-transparent dashes made a dark spot where they crossed.","changed":old+[f"wall-{n}" for n in range(19,35)]}],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='gate-piers']
h.append({"id":"gate-piers","for":["decorator","reviewer"],"text":"The gates in the pits' corridors (_jz5 to _jzc) stand under the gallery and are drawn at their true width: a short pier on each side, 14 px open between them (F003). The gap of 4 px between each pier and the corridor's side line is meant; it reads as one of the dashes' gaps.","applies_to":{"box":[892,800,1169,1248]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md';r=open(p).read()
a=r.index("## This round");b=r.index("## Drawn")
r=r[:a]+"""## This round
- F003, fixed: the eight gates in the pits' corridors have their true width, 14 px, with a short pier on each side, dashed under the gallery.
- The brief changed only by a note handed to the decorator and the settled finding F001, which stays as it was.

## Earlier rounds
- F001 (r1): the sand in the four pits is natural ground, the stone border and ramps are laid floor.

"""+r[b:]
r=r.replace("round r1\n","round r2\n",1)
r="\n".join(l for l in r.split("\n") if not l.startswith("- It reports no line at the doors"))
r=r.replace("- Door frames, the stone blocks","- The stone blocks")
open(p,'w').write(r)
