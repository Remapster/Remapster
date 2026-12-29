import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The four teleporter platforms now have a square base round their ring, and the lines of all 14 flights are as wide as the treads in the texture. Walls, floor and doorways are as before, and right. No new findings."
d['changes']=[
{"id":"F001","status":"fixed","why":"All four platforms, at (832, 960), (1088, 960), (832, 1216) and (1088, 1216), are a 20 by 20 px square round a ring of r=6, without fill. The ring fits the disc in the texture, and the square is clear of walls and doorways."},
{"id":"F002","status":"fixed","why":"The lines of all 14 flights are 12 px long, centred in their corridors, and match the treads in the texture."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("# Review r0 of 73/1, Zhayolm Remnants\n\nNo findings. All 18 cells were compared with the texture, the height map and the game map.","# Review r0 of 73/1, Zhayolm Remnants, after the zone review\n\nF001 (teleporter platforms) and F002 (width of the stairs) are fixed. No new findings. All 18 cells were looked at again; only the platforms and the stairs changed.")
a=s.index("- **Rings in the");b=s.index("- **Height tone**")
s=s[:a]+"- **Teleporter platforms**: the game map does not draw them. They are in the texture and now have the form F001 asks for. I see only this map, so I could not compare them, or the stairs, with maps 73/2, 73/3 and 73/6 myself.\n"+s[b:]
open(p,'w').write(s)
