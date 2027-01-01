p='out/drawing.svg'; s=open(p).read()
def add(before,pid,pts):
    global s
    k=s.index(f'<path id="{before}"')
    s=s[:k]+f'<path id="{pid}" class="rm-s-wall_built" data-layer="walls" d="{pts}"/>\n'+s[k:]
add('wall-t54a52','wall-gate-283','M796,1250 L812,1265')
add('wall-t1fba0','wall-gate-288','M1139,934 L1165,934')
add('wall-t2e337','wall-gate-282','M1140,1424 L1164,1424')
open(p,'w').write(s)
import json
p='out/handoff.json'; h=json.load(open(p)); i=next(i for i,e in enumerate(h) if e['id']=='closed-gates')
common=" No exit lies behind, and nothing in the data or the 3D view shows that a player opens it, so a wall line stands at the gate (E-01, ticket-2026-12-31), on purpose across the door of the brief. What lies behind stays, with paler lines (F-03). It gets no name, no arrow and no gate lines of R-03."
new=[("north-gate-shut",[1136,770,1168,936],"The north gate _288 is a shut wooden double door."),
("south-gate-shut",[1040,1420,1174,1528],"The portcullis _282 is down. The curved tunnel behind it is a covered way (E-08)."),
("west-gate-shut",[656,1224,816,1309],"The portcullis _283 is down. The curved tunnel behind it is a covered way (E-08).")]
h[i:i+1]=[{"applies_to":{"box":b},"for":["decorator","reviewer"],"id":n,"meant":True,"text":t+common} for n,b,t in new]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
