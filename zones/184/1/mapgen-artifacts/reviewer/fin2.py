import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The name First Floor is there now, at the place the game map prints it. Nothing else on the map changed, and nothing is open."
d["new"]=[]
d["changes"]=[{"id":"F003","status":"fixed","why":"First Floor is a place label centred at 1024,416, the type and position the finding gives for Basement on 184/15. It lies between two grid lines and 48 px clear of the outside line. The game map's tildes are left off, which is fine: they are ornament."}]
json.dump(d,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Review r0 after the zone review, map 184/1, Lower Delkfutt's Tower

F003 is fixed: First Floor stands under the title, where the game map prints it. No new finding, none open.

## Unsure of

- Whether the name matches Basement on 184/15 was judged by the position and type given in the finding, as this folder holds only this map.
- I had let the missing name pass in the first review, on the decorator's word that it belongs to the title.
""")
