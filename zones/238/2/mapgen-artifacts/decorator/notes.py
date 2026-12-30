import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='river-name-place']
h.append({"id":"river-name-place","for":["reviewer"],"text":"Blacktea River lies on the river at (1518, 755), one line, turned 62 degrees, as the remark river-name-on-water asks; this goes before the position in water-names.json. svgq.py labels reports the grid line x 1472: only the corner of the text's box reaches it, the letters start just east of it. The level grid line y 704 passes through the first letters; the remark gives the exact place, so it was not moved.","applies_to":{"box":[1465,678,1567,834]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("- Blacktea River stands 10 px above its given position, as a grid line ran through it.\n","")
s+="""
# Regeneration run of 2026-12-30, round r0
- `river-name-on-water`: done as written. Blacktea River is on one line on the river, middle at (1518, 755), turned 62 degrees, type unchanged. It replaces the earlier place on the paper south-east of the river.
- `pond-green-water`: still holds; lake and river are `rm-f-pond`, `rm-f-water` is nowhere.
- Nothing else changed: the other names, the water and the buildings are as they were.
- Unsure: the label check reports the grid line x 1472 at the name. In the preview the letters stand just east of it; only the corner of the text's box reaches it. The level grid line y 704 passes through the first letters. Both follow from the place the remark gives, so I left it there.
- Unsure: 238/1 was not at hand, so whether the two river names match is not checked.
"""
open(p,'w').write(s)
