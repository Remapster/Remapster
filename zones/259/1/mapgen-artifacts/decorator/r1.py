import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-names': e['text']=e['text'].replace('The two passages lead','The three passages lead')
h+=[
{"id":"gate-sides-not-dashed","for":["cartographer","reviewer"],"text":"F002: the gate bars now stand at the ways to 259/2 and 259/8, but compose still draws the sides of the way past them as plain lines. A gate lies over both ways, so they should be dashed (E-02). That is set on the floor in the drawing, which is the cartographer's: data-covered=\"yes\" on floor-2 (north) and floor-3 (east). The way to 259/15 is dashed already.","applies_to":{"box":[1384,670,1416,716]}},
{"id":"gate-bars-on-wall","for":["reviewer"],"text":"decor-check reports the four gate bars (gate-north.w, gate-north.e, gate-east.n, gate-east.s) as fills on wall-1, wall-2, wall-10 and wall-11. This is meant: each bar stands on the end wall of the channel, as on the game map (F002). The way to 259/15 has no bar, as the game map draws only a thin line there.","applies_to":{"box":[1348,704,1452,720]}}]
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"partly","text":"The bars stand: one on each side of the way at both gates, 39 by 8 px, rm-f-paper rm-s-building on landmarks, centred on the end wall at y 712 and x 1784, the way between them open. I looked at the sides in the preview: they are still plain lines at both gates. compose takes that from the floor past the gate, which is the cartographer's: floor-2 and floor-3 need data-covered=\"yes\" (E-02). It is in my handoff as gate-sides-not-dashed.","changed":["gate-north.w","gate-north.e","gate-east.n","gate-east.s"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace('decorator, r0\n\nThere were no remarks and no findings.','decorator, r1\n\nThere are no remarks.\n\n## Findings\n- **F002**, partly: the four gate bars are drawn at the ways to 259/2 and 259/8. The sides of the way past them are still plain lines; to dash them, the cartographer has to set `data-covered="yes"` on `floor-2` and `floor-3`.')
s=s.replace('**Landmarks, decorations, labels**: none. The game map shows no landmark and prints','**Landmarks**: the gate bars, two at each of the two gates.\n- **Decorations, labels**: none. The game map prints')
i=s.index('- At the east door'); s=s[:i]+'- The way to 259/15 at the south-east chamber is open since r1 and has no bar, as the game map draws only a thin line there. I have not seen how map 15 draws its side.\n'
open(p,'w').write(s)
