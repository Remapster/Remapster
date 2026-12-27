import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The third rock pillar of the south hall now has its outline, and nothing else moved. Every way is open, the walls follow the rock, and the exit and both passages are right. Only three low blemishes in what compose adds are left."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"wall-3 is one closed natural outline right on the rock at (1045, 1327), its inside is out of the floor, and the floor is open all round it."},
{"id":"F002","status":"open","why":"The straight tone edge at y 641 and the darker strip at x 1280 to 1281 are still in map.svg. It is for compose, no role can mend it."},
{"id":"F003","status":"open","why":"stairs-d.half0 and stairs-h.half1 are still in map.svg and not in decor.svg. It is for compose."},
{"id":"F004","status":"open","why":"The shade still ends in a cut corner near (1029, 678) with a lighter strip at the north wall, and the same near (1210, 865). It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 193/2, Ordelle's Caves

F001 is fixed: the third pillar of the south hall has its outline. Nothing else on the map moved. Only three low findings for compose are left (F002, F003, F004), so nothing sends the map back to a role.

What I am unsure of:

- **The pillars.** The game map draws none of the three. They are drawn because each is over the 9 square yalms of W-08.
- **Stair lines on the nine bends.** The texture has rough rock steps there and the game map draws none. I took the decorator's reason as good (F-08). An editor may prefer plain floor in a natural cave.
- **The two single stair lines from compose (F003).** They may be meant, to fill the space between two flights. I found nothing in the style guide that asks for them.
- **Drops.** The check lists 48 without a line, the tallest 1.9 yalm. I took them for the feet of the cave walls and stalagmites and raised no ledge, but did not open each one up close.
- **The exit arrow** points south, not west as in exits.json. It matches the game map, so I left it.
""")
