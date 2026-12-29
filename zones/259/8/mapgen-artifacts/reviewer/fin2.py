import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The three gates are now outlined paper bars, one on each side of the open way, as F001 asked. The rest of the map is as it was: true shapes, all ways open, walls joined. No new fault."
d["changes"]=[{"id":"F001","status":"fixed","why":"gate-west, gate-southwest and gate-north are rm-f-paper rm-s-building on landmarks, one bar of 39 by 8 px on each side of the way, and the way between them is open, as the finding describes."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('What I am unsure of')
r="""# Review of 259/8, after the zone review

F001 is fixed: the three gates are drawn as it describes. No new findings. All 11 cells of this review looked at; reach, lint, doors and decor-check are clean.

"""+r[i:]
r=r.replace("- **Gates**:","- **Gate bars and the other maps**: my data shows this map only, so I checked the bars against the words of F001, not against the drawings of the other maps. Their outline stands less than 1 px from the chamber's wall, so at normal size the two lines nearly read as one. Whether the other maps have the same distance is for the zone review to see.\n- **Gates**:")
open('out/report.md','w').write(r)
