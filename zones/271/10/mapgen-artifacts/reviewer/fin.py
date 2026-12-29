import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Four chambers and their tunnels, all on one floor, drawn as the data has them and as the game map composes them. All six ways to other maps are open and fade out, the middle tunnel is open, and the walls join. No findings."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 271/10, Cirdas Caverns [U]

No findings. All ten drawn cells were looked at; lint, reach, doors, drops, labels, leaders and decor-check raise nothing that needs a change.

Unsure of:

- **Middle tunnel, door _pia (1024, 1024).** The data has a rock slab across it; the map leaves the tunnel open. I agree: the game map shows it open, the brief lists a door there, and the floor runs on. Whether the slab is ever shut in play cannot be seen from the data here.
- **Way to 271/14 (992, 1184).** It runs on straight, as on the game map. In the 3D view it turns south into a wide cave almost at once.
- **Game map offset.** The game map's lines lie up to about 10 px off the drawing, mostly south and east. The drawing follows the data (M-03).
- **Tunnel to 271/15.** It climbs about 10 yalms with no change of tone. That is less than one step of tone (15 yalms), so I raise nothing.
""")
