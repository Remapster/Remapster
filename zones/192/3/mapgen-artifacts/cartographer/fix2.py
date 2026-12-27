import json
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"north-walls","for":["surveyor","reviewer"],"text":"mg view of the whole zone shows a plain stone wall right across both north corridors near px y 960, seen from this map (at y 975) and from 192/4 (at y 925). No door is listed there, and I could not tell whether it opens or can be walked through. The brief measures both as walked passages and the game map leaves them open, so they are drawn open. Please check.","applies_to":{"box":[984,926,1064,976]}})
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("## Unsure\n","## Unsure\n- The two passages north to 192/4: the 3D view shows a stone wall across each near y 960, with no door listed. They are drawn open, as the brief and the game map have them. Somebody should check whether these walls open.\n")
open(p,'w').write(s)
