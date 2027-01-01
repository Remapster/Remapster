import json
p='out/handoff.json';h=json.load(open(p))
h.insert(2,{"id":"pale-wall-joints","for":["reviewer"],"text":"At (971, 932) and (1077, 932) a dark stub about 2 px long stands at the foot of each pale side wall. compose makes it: it joins the three lines that meet there at full strength. In the drawing the lines only share their end point. If it disturbs, it is a matter for compose; the other maps with pale low courts may have it too.","applies_to":{"box":[964,924,1084,938]}})
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+"\n")
p='out/report.md';s=open(p).read()
s=s.replace("## Unsure\n","## Unsure\n- At the foot of the two pale side walls, (971, 932) and (1077, 932), the preview shows a dark stub about 2 px long. It comes from the way compose joins lines, not from the drawing, so it is left for the reviewer to judge.\n")
open(p,'w').write(s)
