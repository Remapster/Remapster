import json
h=[x for x in json.load(open('out/handoff.json')) if x['id']!='rooms-not-gold']
h=[{"id":"gold-buildings-closed","for":["reviewer"],"applies_to":{"box":[525,590,1395,925]},"text":"gold-buildings (R-06): the agency, both warehouses, the restaurant, Galvin's and the three houses on the eastern terraces are closed gold shapes traced from the game map. Their doors and rooms no longer show, so the open porches asked for in F009 are gone on purpose. The shapes differ from the rooms' floor by up to about 10 px, most at the agency's south side and the restaurant."},
{"id":"loading-platform-pale","for":["reviewer"],"applies_to":{"box":[1071,646,1112,680]},"text":"The game map gives the loading platform in the back yard a pale yellow, between its floor and its gold. It is a platform with a stair that people walk on, not a building, so it stays floor."}]+h
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F014","reply":"fixed","text":"water.pool-north now has the point (422,934), so the water ends on deco.ground-pool-west; no paper shows between them at zoom 5.","changed":["water.pool-north"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Port Bastok, 236/0, round r0

**Feedback gold-buildings: done**
- Each building the game map fills with gold is one gold shape with its outline, traced from the game map: Air Travel Agency with its four porches and their inner lines, Warehouse 1 and 2, Steaming Sheep Restaurant, Galvin's Travel Gear, the three houses on the eastern terraces.
- The two ore heaps, the two stores by Harbor Way (now one shape with an inner line) and the seven stalls are traced again in the same way.
- The stairs inside the agency and the warehouses are removed, and the old open porches with them.

**Finding F014: fixed.** The north pool's water ends on its line.

**Also changed**
- Stairs have a line every 4 to 6 px (F-08); they had 8 to 10.
- Drawbridge's label stands 3 px clear of the lines on the deck.
- The land line east of the ore heaps ends on the large heap.

**Kept from earlier runs**: F002, F004, F006, F007, F008, F010 and F011 are as they were. F009 asked for open porches at the agency; gold-buildings goes before it, so the porches are closed now.

**Unsure**
- The loading platform in the back yard is pale yellow on the game map, between floor and gold. People walk on it, so it stays floor.
- The leaders of the two warehouses, the agency and the restaurant cross the land edge besides the street edge, as on the game map.
- Harbor Way, North Gate and Drawbridge have the small door type, to fit between the lines. They are faint.
- The river's south bank west of x 192 is carried on by eye.
""")
