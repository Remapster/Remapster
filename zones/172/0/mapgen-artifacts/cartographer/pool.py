import json,re
from pathlib import Path
p=Path('out/drawing.svg'); s=p.read_text()
def one(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
one('<path id="wall-11" class="rm-s-wall" data-layer="walls" data-pit="1" d="M1005,1452 L994,1452 L986,1445 L985,1438 L990,1431 L999,1428 L1005,1428 L1010,1436 L1008,1443 Z"/>\n','')
one('id="wall-t60681" class="rm-s-wall" data-layer="walls" d="M1005,1428 L1039','id="wall-t60681" class="rm-s-wall" data-layer="walls" d="M1005,1452 L994,1452 L986,1445 L985,1438 L990,1431 L999,1428 L1005,1428 L1039')
p.write_text(s)
h=Path('out/handoff.json'); j=json.loads(h.read_text())
i=[k for k,e in enumerate(j) if e['id']=='southwest-pit']; assert len(i)==1
j[i[0]]={"applies_to":{"box":[985,1428,1010,1452]},"for":["decorator","reviewer"],"id":"southwest-pool-open",
"text":"The round hole at the west end of the southwest tunnel is a pool, by the remark southwest-pool-is-water: seen in the game, filled from wall to wall with murky brown water, a little below the path. No pit and no floor there. wall-t60681 runs round it and is open toward the tunnel on purpose, from (1005,1428) by (1010,1436) and (1008,1443) to (1005,1452), where the floor ends. Decorator: please put the water back (water.pool) and its edge on that open side (water.pool-edge). The brief's water list lacks this pool. This replaces southwest-pit and overrules F004."}
h.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
