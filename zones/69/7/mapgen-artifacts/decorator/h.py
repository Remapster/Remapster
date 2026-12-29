import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='columns-left-out']
for e in h:
    if e['id']=='one-way-drops':
        e['text']+=" The arrow on ledge-1 stands north of the ice pillar in the hall and further back on its shaft than the stencil's anchor, so that its whole head lies between the ledge line and the pillar, on the low side, and touches neither."
h.append({"id":"ice-pillars","for":["reviewer"],"text":"The three ice pillars are drawn after F002, though the game map leaves them out: ice-pillar-north, ice-pillar-hall and ice-pillar-southeast, traced from the outer rim of the white rings in the texture. The ice sheet in the north chamber and the dark hollow are floor and stay plain.","applies_to":{"box":[916,760,1230,1230]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"All three ice pillars are drawn as rm-s-building outlines filled with rm-f-paper, traced from the outer rim of the ring in the texture, about 24 px wide. The south-east one keeps its lobed shape and stays just clear of the cave wall. I moved one-way-1 north and back, so that its head lies between ledge-1 and the pillar and touches neither. I could not see maps 3, 9 and 10 from here, so please compare the shapes with theirs.","changed":["ice-pillar-north","ice-pillar-hall","ice-pillar-southeast","one-way-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace(", r0\n\nNo remarks and no findings were open.",", r1\n\nNo remarks are open. F002 is fixed: the three ice pillars are drawn, and the arrow on ledge-1 has moved clear of the one in the hall.")
r=r.replace("the game map draws none. The three ice columns are left out, as on the game map.","the three ice pillars, after F002. The game map draws none of them.")
i=r.index("- Whether the editors want the ice columns")
r=r[:i]+"- Whether the pillars match those on maps 3, 9 and 10, which cannot be seen from this sandbox.\n"
open('out/report.md','w').write(r)
