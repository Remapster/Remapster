import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if not e['id'].startswith('cave-rock-')]
for e in h:
    if e['id']=='cave-ledges':
        a="drawn closed, with the floor's colour inside."
        assert a in e['text']
        e['text']=e['text'].replace(a,"drawn closed, with the floor cut out and bare paper inside, as at the boulder in the arena. It is no hole and no pit, so it has no mark, and nobody needs to reach its top. The four rocks are at (984, 863), (1121, 936), (927, 1112) and (1065, 1185).")
        b="The other three caves are the same shape, turned."
        assert b in e['text']
        e['text']=e['text'].replace(b,"The caves are alike but not simply turned copies: the rock's notch lies on the low side of the ledge in all four, and each outline follows its own heights.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([
 {"id":"F003","reply":"fixed","text":"Right, the height map has the low ground at the north-west of the rock in I-7, and at the south-east in G-9. ledge-12 and ledge-20 now follow your points: the notch is on the low side and the whole rock is inside. ledge-7 and ledge-15 match their heights and stay as they are.","changed":["ledge-12","ledge-20"]},
 {"id":"F004","reply":"fixed","text":"The inside of all four outlines is cut out of floor-1, along the same points as the lines, in I-7 and G-9 along the corrected ones. Bare paper shows there in the preview, as at wall-7. No hole or pit mark.","changed":["floor-1"]}
],open('out/replies.json','w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
i=t.index('## This round'); j=t.index('## Drawn')
t=t[:i].replace('round r1','round r0 of the run of 2026-12-31')+'''## This round
- ticket-2026-12-31, both parts done; it asks the same as F003 and F004.
- F003, fixed: the rock in the north-east cave (`ledge-12`) and in the south-west cave (`ledge-20`) is drawn again after the height map. The notch is now on the low side of the ledge, and no part of the rock is left outside.
- F004, fixed: the four rocks at the cave ledges are cut out of `floor-1` and show bare paper, with no hole or pit mark. `ledge-7` and `ledge-15` were checked against the heights and did not change.
- The handoffs cave-rock-nw, -ne, -se and -sw are gone: with no floor inside, the rocks are no islands any more. What they said is in cave-ledges.
- Nothing else in the drawing changed.

'''+t[j:]
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("- The three other round caves use the ledge measured in the north-west one, turned: the caves have one shape (T-07).","- The ledge in the south-east round cave is the one measured in the north-west, turned by half. The ledges in the north-east and south-west follow their own heights.")
r(" The tops of the four closed rocks are islands, marked as meant."," It finds no islands.")
k=t.index("- `drops` still lists"); t=t[:k]+"- `drops` lists 63, the tallest 3.5 yalm. None was looked at again this round, as no finding or remark is about them.\n"
r("- The deck edges are strong","- The shadow at the foot of the cave ledges (F005, for compose) is still hardly to be seen in the preview. I left it to compose.\n- The deck edges are strong")
open(p,'w').write(t)
