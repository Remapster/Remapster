import json
h=[
{"id":"no-wood-at-the-rim","for":["reviewer"],"text":"Remark wood-round-the-arena: no wood is drawn, as the data shows none. The rim is a flat, ragged fringe of ground that ends over empty air; it lies at or a little under the floor's height and nothing stands on it. Seen in the texture and height maps all the way round and in 3D views from the island towards most parts of the rim. What stops people is the unseen wall of stops.geojson.","applies_to":{"box":[448,520,1592,1528]}},
{"id":"third-lone-pillar","for":["cartographer","reviewer"],"text":"There are three lone pillars, not two: one more stands at (1166,679), as mg view and a base in the height map show. It is drawn as a landmark like those at (1281,717) and (1281,853). No wall line is needed.","applies_to":{"box":[1150,663,1182,695]}},
{"id":"altaieu-inside-the-rim","for":["reviewer"],"text":"Al'Taieu stands small and pale beside the south-east ruin, as the name of a teleport (N-02), with no arrow and no opening in the rim. Its place (1224,1140) was set by hand and is not exact. Two markers set by hand lie farther south, swirling_vortex at (1225,1224) and promyvion_exit at (1304,1304), the latter marked for zone 33 too. No picture shows which spot is right; please check it in the game.","applies_to":{"box":[1155,1070,1400,1310]}},
{"id":"shrubs-without-a-game-map","for":["reviewer"],"text":"The 15 bushes stand where the models have shrubs and small trees. This map has no game map to draw them after, so they follow the data. Each stands for one or more plants, drawn larger than they are.","applies_to":{"box":[720,590,1400,1260]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Apollyon, map 38/0: decorator, round r0

## Remark
- **wood-round-the-arena**: nothing drawn. The data shows no wood round the open ground. The rim is a flat, ragged fringe of ground over empty air, with no trees on it. I looked at the texture and height maps all the way round, and in 3D towards most parts of the rim. An unseen wall stops people there.

## Drawn
- North-west ruin: four pillars and the edge of the low platform.
- South-east ruin: four pillars and the three steps of the platform.
- Three lone pillars, one more than the cartographer's note lists: (1166,679).
- 15 bushes where the models have shrubs and small trees.
- One name, Al'Taieu, from the brief's table of exits.

No water: the brief lists none. No red arrows: the stops data has only unseen walls here, no drops.

## Unsure
- Where the way to Al'Taieu is. The brief's place, in the middle of the south-east ruin, was set by hand; two markers lie 84 and 180 px away from it. If one of them is the right place, the name should move there.
- Whether the bushes are wanted, as this map has no game map. They are easy to take out: `shrub-1` to `shrub-15`.
""")
