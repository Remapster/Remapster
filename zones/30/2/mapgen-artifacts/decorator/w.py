import json
h=[{"id":"no-decor-on-game-map","for":["reviewer"],"text":"The game map of this map draws only the edges of the land, the light ground, the title and the compass. It prints no other name and draws no water, building, stairs, road, tree or other symbol, and the data has no water or rooms. So decor.svg is empty, on purpose, also now that the central land has no floor (remark central-land-unreached). The 3D shows many trees; they are left out because the game map draws none (L-07). The only labels are the two zone names of the brief's table of exits."},
{"id":"zone-names-as-teleports","for":["reviewer"],"text":"Monarch Linn and Misareaux Coast (F009, F010) are lettered as teleports to another zone: type door, no arrow (N-02). features.geojson has no door, gate or boat there, only zone markers, and one 3D view from each island, towards the place, shows only grass, plants and rock. The markers at (636, 940) and (1764, 1105) stand off the drawn floor; the labels follow the places in the table of exits instead.","applies_to":{"box":[532,970,1800,1130]}}]
json.dump(h,open('out/handoff.json','w'),indent=2)
r=[{"id":"F009","reply":"fixed","text":"Monarch Linn stands above its island, type door, one line, no arrow; text from the brief's table of exits. To the right it would have run into the pale tip of the central land (wall-2). It keeps 3.4 px from wall-37. The data has no door, gate or boat there, so it is a teleport's name.","changed":["door.monarch-linn"]},
{"id":"F010","reply":"fixed","text":"Misareaux Coast stands to the right of its island, level with the place, type door, one line, no arrow, lettered like Monarch Linn; text from the brief's table of exits. It keeps 12 px from wall-28 and is clear of the jump line. The data has no door, gate or boat there.","changed":["door.misareaux-coast"]}]
json.dump(r,open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 30/2 (Riverne - Site #A01)

There were no remarks for this role in this run, and two findings.

## Round r0

- F009, fixed: **Monarch Linn** stands above the island at E-8. There was no room to its right, where the pale central land begins.
- F010, fixed: **Misareaux Coast** stands to the right of the island at L-9, level with the place.
- Both are small and pale, with no arrow, as names of teleports to another zone (N-02). The texts are those of the brief's table of exits.
- The preview was looked at whole, and close up at both names. The label and decor checks are clean.

## The map as it stands

- **Decor**: none. The game map has no water, landmarks, stairs or trees, only the edges of the land.
- **Labels**: the two zone names. The game map prints no names but the title.
- **Left out**: the trees of the 3D and the loose floating rocks, which the game map does not draw. Home point 1 is on 30/1, so it has no label here.

## Unsure

- That both places are teleports is concluded from the closed islands and from the data, which has no door, gate or boat there. Nobody tried it in the game for this round.
- The ticket calls the two places exact; the brief's table still says "set by hand, not exact", and the exits.json placed here is empty. The names would stay right if a place moved a little.
- The game map fills parts of the central land light, like the islands. That is a known difference (central-land-no-floor).
""")
