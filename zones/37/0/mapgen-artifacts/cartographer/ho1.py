import json
h=json.load(open("out/handoff.json")); d={e["id"]:e for e in h}
d["no-zone-line"]["applies_to"]={"box":[700,560,1350,1270]}
d["no-zone-line"]["text"]="The halls and corridors are one piece with no exit in the wall. The brief has no zone line here: people arrive at and leave from the round platforms by teleport. No opening in the outer wall is missing."
r=d["shaft-rim"]; r["for"]=["decorator","reviewer","editor"]; r["meant"]=True
r["applies_to"]={"box":[770,1355,1280,1480]}
r["text"]="Five supports close the rim round each pit, so its four lower pieces are cut off: floor, with data-unreached on their walls (F-03). The two upper pieces, beside the rails, join the corridor floor with no step and stay reached. The line of the pit is one closed line and keeps full strength all round. One doubt: the walkable and reachable data runs on under the three beams (middles (797,1357), (931,1357), (864,1465), and 320 px further east). By the 3D view and height map the beam's underside is at about -72.9 there and its foot rises about 0.5 yalm over the rim, which leaves 2 yalms of headroom only on a strip under 1 yalm wide at the pit's lip. Drawn closed; not tried in the game."
s=d["shaft-supports"]
s["text"]="The five supports of each shaft are closed outlines across the rim with bare paper inside. From three of them a beam runs on over the pit to the ring, at about 210, 330 and 90 degrees from the ring (0 east, clockwise). The beams are not drawn; the decorator may show them."
json.dump(h,open("out/handoff.json","w"),indent=1)
W=["floor-6","floor-8"]+[f"floor-{i}" for i in range(10,18)]+["wall-t5264b","wall-1"]+[f"wall-{i}" for i in range(8,28)]
json.dump([{"id":"F001","reply":"fixed","text":"All five supports now stand across the rim in both shafts, as closed built outlines from the outer wall to the pit edge with no floor inside. The four pieces of rim behind them are floor of their own, and their outer walls and the three lower supports have data-unreached. The two upper supports keep full strength, as the reached pieces beside the rails end at them. The pit's line stays one closed line at full strength, since it also borders the reached platform. At the three beams the floor data does run on underneath; I measured under 1 yalm of width with 2 yalms of headroom, so I drew them closed and named the doubt in the handoff shaft-rim.","changed":W}],open("out/replies.json","w"),indent=1)
t=open("out/report.md").read()
def rep(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
rep("round r0\n\nFirst drawing. No remarks and no findings were open.","round r1\n\n## This round\n- F001, fixed: the five supports of each shaft are drawn across the rim, and the four pieces of rim they cut off have paler walls. In r0 I had left the supports out as narrow nooks, which was wrong: they take the whole width of the rim. Nothing outside the shafts changed.\n- The brief changed only by my own handoff texts; nothing to redraw.")
rep("small jogs at gates and in the east chamber, and the shaft supports (W-07)","and small jogs at gates and in the east chamber (W-07)")
rep("- The shaft rims: floor here, by slope and data; the surveyor reads them as no walking ground.","- The shaft rims: the two upper pieces are reached floor here, by slope and data; the surveyor reads the rims as no walking ground.\n- The three supports with beams: the floor data runs on under them, but there is hardly room to pass. Drawn closed, not tried in the game.")
rep("- `reach`: one island, the whole map, as there is no zone line; marked as meant.","- `reach`: the main floor is an island, as there is no zone line, and so are the eight cut-off pieces of rim; all marked as meant.")
rep("## Outside the sandbox\n- One","## Outside the sandbox\n- In r0, one")
open("out/report.md","w").write(t)
