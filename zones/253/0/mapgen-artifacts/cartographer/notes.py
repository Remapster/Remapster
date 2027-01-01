import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='k9-mouth':
        e['text']="The mouth of this tunnel is drawn about 7 px wide from line to line, 2 px wider than on the approved original, so that it reads as open (F006, ticket-2026-12-31). The true floor at its neck is narrower. This difference from the original is on purpose."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F006","reply":"fixed","text":"The two ends are 7 px apart now: wall-4 ends at (1466,1133), wall-5 at (1466,1140), each moved 1 px outward together with the point before it. The floor's edge (floor-2) follows both lines. On the composed preview there is clear light between them, and the mouth lines up with the dashed sides to within 1 px.","changed":["wall-4","wall-5","floor-2"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
new='''# Cartographer, map 253/0, regeneration run of 2026-12-31 (second ticket), round r0

One change in the drawing: the tunnel's mouth in K-9.

- **ticket-2026-12-31, F006 (fixed):** wall-4 now ends at (1466, 1133) and wall-5 at (1466, 1140), 7 px apart instead of 5. The point before each end moved 1 px with it, and so did the floor's edge. On the preview the mouth reads as open. It is a little wider than the true floor there, and 2 px wider than on the original (5/0), on purpose.
- **ticket-2026-12-31, F007:** the small mountain stencil in H-9 is the decorator's. No wall or floor changes for it.
- **small-hollows-out:** still done. None of the eight hollows has a line or a hole in the floor.

Nothing else was changed. The original keeps its narrower mouth, unless somebody changes it there too. The points under "Still unsure" and "Unsure" below still stand.

'''
r=r.replace('`svgq reach` still reports the narrow tunnel mouth in K-9; it is open, and its lines are the original\'s.','(The tunnel mouth in K-9, named here before, is settled by F006 above.)')
open('out/report.md','w').write(new+r)
