import json
p='out/handoff.json'; h=json.load(open(p))
h=[x for x in h if x['id']!='lift-leader']
h.append({"id":"lift-leader","for":["reviewer"],"text":"The leader of the label Lift crosses the lift's ring, one ledge and the wall point between the east and south wings, so the leaders report marks it. The name does not fit in the hall, and every way out crosses the ring and the hall's edge.","applies_to":{"box":[1020,1020,1165,1135]}})
json.dump(h,open(p,'w'),indent=1)
p='out/notes.md'; s=open(p).read()
s=s.replace("- The lift has no label: no file here gives a name for it.\n","")
s+="""
# Round 2

- F003: the lift is named "Lift", south-east of the hall with a leader. The name did not fit in the hall, upright or turned.
- Unsure of: the leader crosses the ring, a ledge and a wall point, more than the rule allows. I found no clearer way out of the hall.
"""
open(p,'w').write(s)
