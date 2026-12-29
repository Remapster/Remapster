import json
p='out/handoff.json'; h=json.load(open(p))
i=[k for k,e in enumerate(h) if e['id']=='small-loop-open'][0]
h[i]={"applies_to":{"box":[1046,1328,1066,1344]},"for":["decorator","reviewer"],"id":"small-loop-closed",
"text":"The west way of the small loop is closed on purpose, by the remark small-loop-rocks-closed: rocks shut it in the game. It ends from the north at y 1333 and from the south at y 1339, with bare paper and no floor between. The game map draws it open. Both ends are reached by the rest of the loop. This replaces small-loop-open and answers F002."}
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("There were no remarks and no findings.\n","""One remark, no open findings. The rest of the drawing is as the last run left it.

## Remarks
- small-loop-rocks-closed: done. The west way of the small loop now ends on each side of the rocks, from the north at y 1333 and from the south at y 1339. The floor between is left out. The walls run round both ends, so the rock inside the loop is now joined to the rock west of it. The handoff small-loop-open is replaced by small-loop-closed.
""")
r("## Drawn\n","## Drawn, from the last run\n")
r("- Small loop, (1056, 1336): it is drawn open, but rocks lie across it and the data has a gap in the walkable floor.\n",
"- Small loop: the two ends are only about 6 px apart, line to line. The preview shows them clearly as two ends, but the gap is narrow at small sizes.\n")
s=s.rstrip('\n')+"""
- The drops check lists 30 places without a line, up to 3 yalm high. The last run took them for clutter and short rock steps. They were not looked at again one by one.
- The wall lines file (walls.svg) and the pictures of the trim `mine` were not in the folder this time. The change was made from the pictures L0 and L1 and the walkable floor.
"""
open(p,'w').write(s)
