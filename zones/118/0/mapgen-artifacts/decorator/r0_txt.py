import json
json.dump([{"id":"F012","reply":"fixed","text":"road.main now bends 3 px south between about x 845 and 900: its north edge runs at y 879 below the rock, as the trail does in the texture. rock.13 stays where it is, clear of the road.","changed":["road.main"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id']!='dynamis-label']
h.append({"applies_to":{"box":[1144,1090,1306,1216]},"for":["reviewer"],"id":"dynamis-label","text":"Dynamis - Buburimu (dynamis-name) stands on two lines on the empty land east of the way to Mhaura, as the cliffs leave no room for it closer by. Meant: the dot of its leader is at (1150, 1097), in the middle of the way, about 15 px west of the point given, which lies on the cliff line wall-te83aa. The leader crosses that one line."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Buburimu Peninsula, map 118/0, r0

Feedback:
- dynamis-name: done. "Dynamis - Buburimu" stands small and pale, type door, on two lines on the empty land east of the way to Mhaura (I-9 to J-9). A leader runs from it to a dot in the way.
- labels-bibiki-onzozo: was done in an earlier run and still holds. No other label moved.

Findings:
- F012, fixed: the road bends 3 px south below the small rock at (874, 875), as the trail does in the texture. The rock stays.
- Kept: F001, F006 and F007.

Unsure:
- The point given for the way into Dynamis, (1165, 1100), is set by hand and lies on the cliff line. The dot stands about 15 px west of it, in the middle of the way.
- The name stands about 60 px below that point, near the arrow to Mhaura: closer by, the cliffs leave no room for it in its size.
- The drop in F-6 (drop.hill-road) comes from the simulated walker and the height map; nobody tried it in the game.
''')
