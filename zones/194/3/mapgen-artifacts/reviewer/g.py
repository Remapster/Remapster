import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The tower's name now stands under the south chamber and the six device circles are gone; nothing else changed. Walls join, the ways are open and all names of the game map are there. Nothing is left open."
d['changes']=[
{"id":"F001","status":"accepted","why":"Marguerite Tower now stands by the drawing as a place label, as F002 asks and as on 194/14. The line under the title still says Map #3; that line is mapgen's, and the name is no longer missing."},
{"id":"F002","status":"fixed","why":"place.marguerite-tower stands centred under the south chamber, between the grid lines at 1216 and 1344, 34 px from the nearest wall, and reads well."},
{"id":"F003","status":"fixed","why":"All six circles are gone; the platforms' sides and steps are still there in the four corners and both chambers."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
i=s.index('Unsure of:')
open(p,'w').write("""# Review r0 after the zone review, map 194/3

Nothing is open. F002 and F003 are fixed. F001 is accepted: the tower's name stands by the drawing now, and the line under the title still says Map #3.

"""+s[i:])
