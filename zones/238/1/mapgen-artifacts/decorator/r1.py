import json
P='out/'
h=json.load(open(P+'handoff.json'))
h=[x for x in h if x['id']!='court-circle']
json.dump(h,open(P+'handoff.json','w'),indent=1)
json.dump([{"id":"F011","reply":"fixed","text":"court.circle is now drawn as one thin plain line without fill, centre (832, 1058), radius 39, measured from the arcs that show between the letters on the game map. The name does not fit in the court beside it, so it stands west of the pond in the usual size of a place, with a leader that ends on the court's floor outside the circle.","changed":["court.circle","place.court"]}],open(P+'replies.json','w'),indent=1)
r=open(P+'report.md').read()
r=r.replace("- The faint circle in Huntsman's Court is left out, for the name.\n","")
r+="""
## Round r1

- F011: fixed. The circle in Huntsman's Court is drawn, and the name stands west of the pond with a leader. Its centre is measured from the lower arcs only, as the name covers the rest on the game map; it may be off by 2 or 3 px.
- The floorplan changed (natural ground, the causeway of the Aurastery, the parapet of the gate). I looked at all my shapes there; none had to move.
"""
open(P+'report.md','w').write(r)
