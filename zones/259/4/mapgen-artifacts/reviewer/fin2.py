import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-61 and wall-62 close both strips at x 1152, and both are filled with canal water; the way keeps its width and its closed end"},
{"id":"F002","status":"fixed","why":"all eight gates named have a bar on each side, 39 by 8 px, paper inside, with the way open between them; the ninth gate at (832, 713) has only a thin line on the game map, so none is right there"},
{"id":"F003","status":"fixed","why":"the four pillars are gone and the water is whole in their place; the notches in the hall's edge stay, as in the data and on the game map"},
{"id":"F004","status":"fixed","why":"at both crossings the lower way's sides are solid in the basin, dashed only under the bridge, and fade past the basin's wall"}]
d['summary']="All four open findings are fixed: the strips by the stone platform are canal, the eight gates have their bars, the hall's pillars are gone and the lower ways have solid sides. The rest is as before and matches the data and the game map. Nothing new to raise."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, 259/4, Rala Waterways [U]

All 52 cells were looked at again. F001 to F004 are fixed; there is no new finding.

Unsure of, and not raised:

- **Likeness to the other maps.** F002, F003 and F004 ask for the same drawing as on other maps of the zone. Those maps are not in this folder, so I checked the sizes and classes against the findings' text only.
- **The gate at (832, 713)** has no bar. The game map draws a thin line there, not the thick bar of the other eight. Whether the map on the other side has one, I cannot see.
- **North-east crossing.** Its canal and outer walls are not in this map's data; they are copied from the south-east one and agree with the game map.
- **Small dark stubs** of about 3 px, made by compose, remain where the lower ways and the way at (832, 713) leave the outer wall. At normal size they hardly show.

What the checks flag and is fine: the 16 bars that decor-check lists lie on the canals' end walls on purpose; the seven doors with "no line" are the open passages; the drops of 1.1 yalm in the hall are barrels and crates; the four islands are the lower ways of another map.
""")
