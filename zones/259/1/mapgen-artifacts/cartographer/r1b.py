import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='passage-77s': e['text']+=" compose dashes the sides here because the gate wall lies over the way (E-02); I set no data-covered. The two 5 px gaps lint reports are the ends of the walkway sides at x 1717, 5 px past the outer wall they cross at x 1712: nothing is open there."
json.dump(h,open(p,'w'),indent=1)
