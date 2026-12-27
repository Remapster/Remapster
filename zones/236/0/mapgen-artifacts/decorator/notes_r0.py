import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id'] not in('galvins-moved','leaders-cross-land-edge')]
d+=[{"id":"west-side-leaders","for":["reviewer"],"applies_to":{"box":[340,290,900,900]},
"text":"labels-west-side gives the places, dots and leaders of Air Travel Agency, Galvin's Travel Gear and Steaming Sheep Restaurant, and goes before N-10 and N-11: their long leaders and the lines they cross (land edge, street edge, Galvin's ledge, the ground line west of the yard) are meant. The leaders of the two warehouses cross the land edge and the street edge as on the game map."},
{"id":"dalha-river-stays","for":["reviewer"],"applies_to":{"box":[820,1135,970,1215]},
"text":"water-names.json suggests Dalha River at (894, 1194). It stays at (890, 1152), because labels-west-side says that every other label stays where it is today."}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Port Bastok, 236/0, round r0

**Feedback labels-west-side: done**
- Air Travel Agency, Galvin's Travel Gear and Steaming Sheep / Restaurant have the anchors, offsets, alignment and leaders the remark gives, to the px. Their ids are the same.
- Each dot stands well inside its gold shape on the preview, clear of its edges. Galvin's leader no longer crosses the river.
- No other label moved.

**Feedback gold-buildings: kept.** It was done in the last run; `decor.svg` is unchanged.

**Kept from earlier runs**: F002, F004, F006, F007, F008, F010 and F011 are as they were. F009 asked for open porches at the agency; gold-buildings goes before it, so they stay closed.

**Checks**: all 14 labels are clear. The leaders check still names all five building leaders for the lines they cross; three are meant by the remark, the warehouses' two follow the game map.

**Unsure**
- `water-names.json` suggests Dalha River 42 px farther south. It stays, as the remark says every other label does.
- The loading platform in the back yard is pale yellow on the game map, between floor and gold. People walk on it, so it stays floor.
- Harbor Way, North Gate and Drawbridge have the small door type, to fit between the lines. They are faint.
- The river's south bank west of x 192 is carried on by eye.
""")
