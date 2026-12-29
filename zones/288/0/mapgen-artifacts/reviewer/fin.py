import json,subprocess
p='out/review-delta.json'; d=json.load(open(p))
o=subprocess.run(['./mgpy','scratch/holes.py'],capture_output=True,text=True).stdout
b=[tuple(map(int,l.split()[:2])) for l in o.splitlines() if l.endswith('bare')]
b.sort(key=lambda t:(t[1],t[0])); assert len(b)>25
cell=lambda x,y:'ABCDEFGHIJKLMNO'[(x-64)//128]+'-'+str((y-64)//128+1)
cs=sorted({cell(*t) for t in b},key=lambda c:(int(c[2:]),c[0])); cs.remove('H-9')
d['summary']="The walls, the ways, the pits and the two covered tunnels match the data and the game map, and every way is open. What is missing are the bare tree trunks that the game map draws all along the ways: only the trees with a crown and three trunks in closed rings have a symbol."
d['new']=[{"role":"decorator","cell":"H-9","box":[966,1090,1086,1214],"ids":[],"severity":"medium","category":"missing",
"title":f"{len(b)} bare tree trunks of the game map are not drawn",
"text":f"The game map draws a dark, tall, pointed trunk without a crown at {len(b)} more places, and the texture map has a trunk hole at each of them. On our map they are only round bites in the wall line that nothing explains (L-01, L-03, L-07). They are what people walk round here, most of all in the south glade and the southeast glade. Your reason in the handoff 'trees', that conifers would crowd the narrow ways, holds for the conifer, not for the trunk itself. Right would be a small plain trunk as the game map draws it: a narrow pointed shape, about 14 px wide and 35 to 40 px high, outline and flat fill, its foot in the bite, the same drawing each time. A conifer is fine too where there is room. Feet of the trunks (middle of the hole, px): "+', '.join(map(str,b))+". Also in: "+', '.join(cs)+"."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write(f"""# Review r0, Escha - Zi'Tah (288/0)

All 40 cells were looked at. One finding, medium, for the decorator: {len(b)} bare tree trunks of the game map are not drawn.

## What I am unsure of

- **The trunks.** There is no stencil for a bare trunk. I ask for a small plain shape as the game map draws it. The editors may prefer conifers there, or bare bites.
- **The spur at (1410, 1553).** The game map draws a short spur to the east there. In the data it is a hollow tree with no floor joining it to the way, so I raised nothing.
- **The great tree in the east.** The game map does not draw it, and the west side of its outline is estimated. The small conifer inside the large outline may read as an islet with a tree.
- **The pits.** The narrow halves are drawn a few px wider than in the data so that the fill shows. The ways past them stay open. The game map has a plain ring at each. Whether there is water in them in the game is not known.
- **The drops.** `finish` lists 2264 drops with no line beside walked floor. I judged them by the height maps of the cells, not one by one: those I saw are the walkable lower slope, roots, crystals and arches over the gullies, as the cartographer's handoff says.
- **The two tunnels.** Both end in the data with no exit listed. They are drawn as covered ways that lead nowhere.
""")
print(len(b),d['new'][0]['text'][-900:]); print(len(d['coverage']))
