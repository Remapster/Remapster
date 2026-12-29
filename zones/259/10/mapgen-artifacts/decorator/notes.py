import json
p="out/handoff.json"; h=[e for e in json.load(open(p)) if e["id"]!="gate-bars"]
for n,f,b in [("north","floor-902",[951,604,969,640]),("northeast","floor-1006",[1344,759,1380,777]),("southeast","floor-975",[1344,1271,1380,1289])]:
    h.append({"id":"way-covered-"+n,"for":["cartographer"],"text":f"The sides of the way past the gate should be dashed, as on the other maps of the zone (F001, E-02): the gate lies over the way. With the gate bars drawn, compose still takes it as not covered and draws plain lines. Please set data-covered=\"yes\" on {f}.","applies_to":{"box":b}})
h.append({"id":"gate-bars-on-wall","for":["reviewer"],"text":"decor-check lists the six gate bars as lying on a wall. That is meant: each bar stands on the wall line at the gate and takes its place, as F001 asks. The way between them is open.","applies_to":{"box":[912,636,1008,644]}})
json.dump(h,open(p,"w"),indent=1)
ids=[f"gate.{a}.{s}" for a,ss in [("north",("west","east")),("northeast",("north","south")),("southeast",("north","south"))] for s in ss]
json.dump([{"id":"F001","reply":"partly","text":"Each of the three gates now has a bar on each side of the way, 39 by 8 px, rm-f-paper rm-s-building on landmarks, with the way open between them. The sides of the way past the gates are still plain in the preview: compose sets data-covered=\"no\" on floor-902, floor-975 and floor-1006. Those floors are in the cartographer's drawing, so I asked in handoff.json for data-covered=\"yes\" there.","changed":ids}],open("out/replies.json","w"),indent=1)
p="out/report.md"; s=open(p).read()
s=s.replace("# Decorator, map 259/10, round r0\n\nThere were no remarks and no findings.","# Decorator, map 259/10, round r1\n\n- **F001**, partly done: the three gates to the other maps have their bars, one on each side of the way. The sides of the way past them are still plain lines, not dashed. That is set on the cartographer's floor, so I handed it on.")
s=s.replace("- **Landmarks and decorations**: none. The game map draws none, and","- **Landmarks and decorations**: only the gate bars. The game map draws no others, and")
s=s.replace("- The game map's thick bars at the three passages are only a wall line here.\n","")
open(p,"w").write(s)
