import json
p='out/report.md'; s=open(p).read()
a="Both are in handoff.json.\n"
assert a in s
s=s.replace(a,a+"- The Consulate's dot is 7.5 px off the data's room floor. It stands in the middle of the roof of the gold building as drawn, which is what people see.\n")
open(p,'w').write(s)
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"consulate-dot-on-roof","for":["reviewer"],"text":"The dot of the Consulate's leader stands in the middle of the roof, clear of its lines (N-11). The leader check calls it 7.5 px off the room's floor: the gold building is larger than the room there, as on the game map.","applies_to":{"box":[780,1215,892,1330]}})
open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
