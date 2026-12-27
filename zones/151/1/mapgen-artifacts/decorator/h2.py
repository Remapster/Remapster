import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='rock-fills']+[{"id":"rock-fills","for":["reviewer"],"text":"decor-check lists the six rock fills as lying on their outlines. That is meant: each follows the inner edge of its outline as compose draws it and laps about a quarter of a px onto it, so that no paper shows between. If the outlines change, the fills must be traced again.","applies_to":{"box":[938,1003,1041,1104]}}]
json.dump(h,open(p,'w'),indent=1)
