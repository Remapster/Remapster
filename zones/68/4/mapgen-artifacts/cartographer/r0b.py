import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='small-chamber-steps':
        e['text']+=" The brief calls the floor above them, about 151 square yalms at (921, 1063), out of reach. It stays floor, as the game map draws the chamber whole and the steps are mostly low; whether people get up there is not tried in the game."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
