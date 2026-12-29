import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The large east hall of 276/1, its corridor and its platform are now drawn as on the game map, so no floor the game maps show is missing from both maps. The maps do not overlap, and agree in name, walls and level of detail. The three small differences in style between them are still there.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"276/1 now has the diamond platform at (1364, 888), the corridor and the square hall (1460 to 1652, 792 to 984), open to each other, in the place and size of the game map and of the walls in the texture. mg view with --of 1 now shows them too, so the cut gives them to this map."},
{"id":"F002","status":"open","why":"276/2 has not changed: shaft.outline is still rm-s-decoration, lighter and thinner than west-square on 276/1."},
{"id":"F003","status":"open","why":"The sides of floor-90 are still solid where the corridor enters the square at (1118, 888); in the finished map it has data-covered=\"no\". 276/2 has dashes at the same kind of doorway."},
{"id":"F004","status":"open","why":"The alcoves of the diamond halls on 276/1 still have a neck with level or upright sides, for instance at (1204, 513) and (1163, 472). The texture has slanted steps there, as 276/2 draws them at (1054, 750)."}
]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0 (second run), zone 276

No new finding. F001, the missing east hall of 276/1, is fixed. F002, F003 and F004, all low, are unchanged and stay open; low findings alone start no round.

The second broken bridge piece on 276/1, at about (1192, 1406), is drawn too.

## Unsure

- **Tone of the east hall**: its corridor is one shade darker than the hall, with a straight edge at x = 1460. The corridor lies at height 460; the hall has no floor in the data, so its height is not known, and the shade there may only be the default. In 3D the doorway is level with the corridor. I raised nothing, as no player goes wrong and it does not concern 276/2. If an editor wants one shade, the hall should take the corridor's.
- **Way into the east hall**: neither the game map nor the drawing joins its platform to the other halls. I do not know how players get there; a warp is possible.
- **Way between the maps**: `passages.json` has no passage between 276/1 and 276/2, only spots that lead to floor without a map. I did not follow those one by one. On 276/1 they all lie at height 338.9, far below the halls.
- **Central squares** (F002, F003): I take them for the same kind of thing on both maps, from the game maps and the corridors that end in them. They may be two different shafts.
""")
