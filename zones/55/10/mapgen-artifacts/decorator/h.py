import json
p='out/handoff.json';h=json.load(open(p))
h.append({"id":"cave-boulder","for":["reviewer","cartographer"],"meant":True,"text":"The small closed shape in the north-east cave (ledge-t4065f) is a boulder about 2 to 4 yalm high; the 3D view shows it. The data counts its top as floor, but nobody needs to get up there. It is filled with paper so that it reads as rock.","applies_to":{"box":[1048,861,1065,880]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("- No stairs:","- The boulder in the north-east cave is filled with paper, so that it does not read as floor. The data has floor on its top; `reach` counts that as an island, and it is meant.\n- No stairs:")
open(p,'w').write(s)
