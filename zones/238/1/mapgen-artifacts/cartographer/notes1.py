import json
H=json.load(open('out/handoff.json'))
D,R="decorator","reviewer"
H=[x for x in H if x["id"] not in("causeway","ground")]
for x in H:
    if x["id"]=="residential-gate":x["text"]=x["text"].replace("as a ledge (1.2 yalm).","as a ledge (1.2 yalm); it runs round two small notches and is open only at the stairs, x 1462 to 1482.")
H+=[{"id":"causeway","for":[D,R],"text":"The two close lines round Aurastery are a causeway of 2 yalm between the outer pond and the moat, as on the game map. Nobody reaches its south-west part, so its lines step back there (F-03): wall-42 and wall-43. The floor stays.","applies_to":{"box":[1286,672,1542,870]}},
{"id":"ground","for":[D,R],"text":"Natural ground (rm-f-floor_field) is on the roads across the land and in the hostel's court. The boundary runs without a line at the ends of the bridges and boardwalks, at the hostel's paved terraces and stairs, and along the parapet of the residential gate. It is a change of ground, no step.","applies_to":{"box":[768,473,1618,1598]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F010","reply":"fixed","text":"All the named ground is now rm-f-floor_field, and floor-1, floor-19, floor-24 and floor-26 are split, the parts meeting edge to edge. Three things go a little past the text. The way south past the passage (floor-20) is natural too, so the road does not change colour at y 1566. The platform west of the moat (x 1267 to 1293, down to y 787) is the same dirt and grass, so the boundary lies at the mouths of the two moat bridges and not across that platform at y 678. The two raised platforms under the hostel's buildings, about (1393, 507) to (1449, 621) and (1466, 507) to (1523, 621), stay laid floor with the paved platform beside them, as their texture is mostly paving; the gold shapes will cover them. At the residential gate the boundary follows the parapet.",
"changed":["floor-1","floor-41","floor-42","floor-19","floor-43","floor-20","floor-22","floor-24","floor-44","floor-25","floor-26","floor-45","floor-46","floor-47"]},
{"id":"F012","reply":"fixed","text":"wall-28 is split at (1286, 787) and (1395, 870), wall-t79d44 at (1293, 787) and (1421, 864). The pieces along the causeway, wall-42 and wall-43, have data-unreached=\"1\"; the others keep their full strength. The floor stays.","changed":["wall-28","wall-41","wall-42","wall-t79d44","wall-43"]},
{"id":"F013","reply":"fixed","text":"The height map confirms the step of about 1.2 yalm at y 1411 in both notches. Each pair now meets at the foot of its notch, at (1447, 1411) and (1497, 1411). Only the stairs are open.","changed":["ledge-t97ba4","ledge-t372de","ledge-t22fbb","ledge-te9f50"]}
],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("cartographer, r0\n\nNo open findings and no feedback. The drawing is new, made","cartographer, r1\n\n## This round\n- F010: the roads across the land, the hostel's court and the platform west of the moat are natural ground. Bridges, boardwalks, stairs and the hostel's paved terraces stay laid floor.\n- F012: the lines of the unreachable south-west causeway at Aurastery step back.\n- F013: the parapet before the residential gate is closed at both notches.\n- The brief changed only by the notes handed on from r0; nothing to draw from it.\n\n## From r0\n\nThe drawing was made")
s=s.replace("## Unsure\n","## Unsure\n- The hostel's raised platforms are paving with patches of grass; they are laid floor for now.\n")
open('out/report.md','w').write(s)
