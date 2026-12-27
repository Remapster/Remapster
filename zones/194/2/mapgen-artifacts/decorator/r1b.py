import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"lilac-tower-twice","for":["reviewer"],"text":"Lilac Tower is a place label since F002. F001, still open, wants the same name in the line under the title. If the editors settle F001 that way, the name stands on the map twice, and somebody should decide whether the label stays.","applies_to":{"box":[973,725,1139,764]}})
json.dump(h,open(p,'w'),indent=2)
p='out/report.md'; s=open(p).read()
open(p,'w').write(s.rstrip()+"\n- F001 asks for Lilac Tower under the title too. With both, the name stands on the map twice.\n")
