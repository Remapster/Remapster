import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='teleport-arrival-h11']
h.append({"id":"teleport-arrival-h11","for":["reviewer"],"applies_to":{"box":[1020,1352,1052,1384]},
"text":"H-11: no name beside the teleport from Dho Gates at about (1037,1369), on purpose. People only arrive there: the remark teleport-name says so, and the brief's table of exits marks it the same way. N-02 gives places of arrival no name. This answers the question in ticket-2026-12-31."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
