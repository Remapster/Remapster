import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Zfech Rise has its mountains and bushes back where the game map has them, the watchtowers stand without their plans, and the number 7 no longer lies on a way. The ways and exits read well, and all that the ticket asks for is there. Three findings stay open, on two signs of Aydeewa Subterrane, for compose and data; no role has anything left to do."
d["remarks"]={}; d["new"]=[]
d["changes"]=[
{"id":"F019","status":"fixed","why":"The three clusters have their bushes, and the mountains stand at x 732 to 1087 over the place of the game map's figure, clear of the sign of z1fa and its number. The name Zfech Rise stands below them, a few px clear of their feet. The clumps set anew elsewhere keep off walls, tunnels and signs."},
{"id":"F020","status":"fixed","why":"The 7 stands above its sign on free land, at about (751, 1385). The way south of the sign and its two walls are clear."},
{"id":"F021","status":"open","why":"The number 2 has left the dashes, so more of the tunnel shows. But it now lies on the pocket's south wall wall-400 at (1138, 791), and its glow fades about 15 px of that wall. The sign itself is unchanged: it stands on the bend of the tunnel and opens to the south, away from it. Right is still: the sign south of the zone line, at about (1104, 812), open to the north, and the number clear of every wall, for instance at (1078, 808)."},
{"id":"F022","status":"open","why":"Looked at the spot again: unchanged, the back of the sign lies on the coast at (479, 1125). No role can move a sign."},
{"id":"F023","status":"open","why":"Unchanged: the sign says 3, exits.json says Map #3, #4. An editor has to say which is right."},
{"id":"F024","status":"fixed","why":"wall-t65229, wall-329 and floor-33 are gone. The three towers stand clear, without dark corners, on floor that runs on under them."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
i=s.index('## Routes'); r=s[i:]
r=r.replace("The sign in I-6 hides its tunnel: raised.","The sign in I-6 still stands on its tunnel (F021).").replace("The number 7 stands on the way in F-11: raised.","The way in F-11 is clear now, the number 7 has moved off it.")
r=r.replace("so the three findings for compose stay until an editor acts.","so F021 and F022 stay until compose places them otherwise. F023 needs an editor's answer.")
a=r.index("- **The other clusters left out.**"); b=r.index("- **Hazklah Islet.** I do")
r=r[:a]+"- **Six clusters of bushes are left out** for want of room, says the decorator. I did not test each of the six.\n"+r[b:]
r=r.replace("The tool lists 1626.","The tool lists 1631, five more than before.")
head='''# Review r1 of 51/0, Wajaom Woodlands

The 77 cells that changed or lie next to a change were looked at. There are no new findings. Nothing is left for a role; three findings stay open for compose and data.

| finding | for | now |
|---|---|---|
| F019, Zfech Rise without bushes and mountains | decorator | fixed |
| F020, the number 7 on a way | compose | fixed |
| F021, sign of z1f8 on the bend of its tunnel | compose | open, medium: the number now touches a wall |
| F022, sign of z1fc on the coast | compose | open, low |
| F023, sign of z1fc says 3, the list 3 and 4 | data | open, low |
| F024, plans of the watchtowers | cartographer | fixed |

## What the ticket asked for

- **Bush in place of hills, signal tower:** done, no hill stencil is left. Judenah Signal Tower is tower-aht-urhgan.
- **Map numbers:** they stand at the signs of Aydeewa Subterrane. Nine of ten are clear of walls, landmarks and names; the 2 of z1f8 touches a wall (F021).
- **Signs:** all ten tunnels have one, and the box at the bottom left names the zone.
- **Banner:** the Empire of Aht Urhgan stands on empty paper in the north-east.

'''
open('out/report.md','w').write(head+r)
