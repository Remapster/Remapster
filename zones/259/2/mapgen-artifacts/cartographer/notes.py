import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='west-end-closed':
        e['text']="Closed on purpose, by the remark west-stairs-shut: nobody can go up the stairs at the west end of the corridor. The two walls and the end at x 576 are one line, and the drawing has no floor west of it. No name and no arrow belong there. The game map draws a small box from x 576 to x 544; the drawing leaves it out. This takes the place of the earlier handoff west-stairs, also where the surveyor's entry of that name still speaks of the stairs."
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
