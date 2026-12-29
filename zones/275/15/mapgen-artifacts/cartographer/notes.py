import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='walls-inside-slab']
h.insert(0,{"id":"width-as-zone","for":["decorator","reviewer"],"text":"For F001 the corridors are 18 px (11.5 yalm) wide and the chambers full octagons 54 px across, on the edge of the walkable floor, as on the other maps of the zone. This replaces the note walls-inside-slab. Traced lines about 3 to 5 px inside are the visible wall faces and have no line on purpose.","applies_to":{"box":[687,916,1463,1175]}})
h.insert(1,{"id":"two-doors-narrow","for":["decorator","reviewer"],"text":"The way narrows to 12 px only at the two doors, _pmc to 275/13 and _pmb to 275/14. The archways without a door, at chambers and halls, are drawn as wide as the corridor.","applies_to":{"box":[914,892,1382,930]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
ids="wall-tc634d wall-tbcfc7 wall-t3ef2b wall-t458d2 wall-ta40ce wall-tf0115 wall-t6f0fa wall-t87744 wall-tc81c0 wall-ta322f floor-1 floor-2 floor-3 floor-4 floor-5".split()
json.dump([{"id":"F001","reply":"fixed","text":"All corridors are now 18 px wide on the edge of the walkable floor, and all eight chambers are full octagons 54 px across, their slanted sides running to the corridor's mouth. Only the two doors, _pmc to 275/13 and _pmb to 275/14, stay 12 px wide. The archways without a door are as wide as the corridor. The outline of the two halls is unchanged except for the wider corridor mouths. I could not see the other maps from here, so please compare the doorway to 275/13 with that map.","changed":ids}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 275/15, round r1

- **F001, fixed.** The corridors are 18 px (11.5 yalm) wide and the eight chambers full octagons 54 px across, both on the edge of the walkable floor. In r0 I had put them on the visible wall faces, which stand 3 to 5 px further in; that did not match the other maps of the zone.
- The way narrows to 12 px only at the two doors, `_pmc` to 275/13 and `_pmb` to 275/14.
- The halls keep their outline; their corridor mouths are wider. The waist of the middle hall keeps its diagonal walls.
- Both ways past the passages are 34 px long. The one to 275/13 has `data-covered="no"`, so that both have solid sides.
- Left out on purpose, as in r0: cornices, brackets, blind doorways, corner slabs, wall feet, small posts and low platforms. `svgq.py finish` therefore still lists drops in the halls with no line.

Unsure of:
- F001 speaks of doorways. I took it to mean the two doors, and left the archways without a door as wide as the corridor.
- I cannot see 275/13 and 275/14 from here, so whether the doorways match theirs is for the reviewer to check.
''')
