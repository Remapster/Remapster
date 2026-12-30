import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='trees-fewer':
        e['text']="The game map draws 36 narrow trees along the road; 21 stand here. The stencil is about four times as wide, and at the other 15 spots it would touch a field wall, a ledge or another tree. Most of the 21 stand up to about 40 px from their place. No crown lies on the road any more (L-07): tree.3, tree.5, tree.6 and tree.34 moved 4 to 7 px. tree.14 had no room between road and cliff in G-8 and moved 52 px north-east, to (932, 924)."
h+=[
{"id":"partings-arrow","for":["reviewer"],"applies_to":{"box":[556,1268,602,1326]},"text":"The red arrow across ledge-4 follows the remark partings-drop-arrow: at (576, 1297), pointing north, 0.4 of its size. It stands on the vertical grid line at x 576, because the remark gives that spot. Nobody tried the drop in the game as far as I know."},
{"id":"crystal-chains-laid","for":["reviewer","cartographer"],"applies_to":{"box":[1328,775,1496,1370]},"text":"chain.1 to chain.5 have the points of the remark crystal-ridges-as-chains; compose lays the links. Short bits of the walls under them show past the links where the walls run on to the cliff, by up to 10 px. The way round the north tip of chain.5 at (1388, 1289) is open on purpose (crystal-way-round). chain.4 in K-9 has no wall under it."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 91/0, round r0 (2026-12-30)

The work of the last run stays, except for the changes below. No open findings.

## Remarks
- **partings-drop-arrow:** done. One red one-way arrow, `drop.partings`, crosses ledge-4 at (576, 1297) and points north, at 0.4 of its size. It is clear of the west wall and of the bend of the ledge.
- **crystal-ridges-as-chains:** done. Five lines, `chain.1` to `chain.5`, have the points of the remark. compose lays three links on the first and the last, one on each of the short ones.

## Changed for the style guide
- **Trees and road (L-07):** five crowns lay on the edge of the road. tree.3, tree.5, tree.6 and tree.34 moved 4 to 7 px. tree.14 had no room beside the road in G-8 and moved 52 px, to (932, 924).
- **Crawlers' Nest [S], both names (N-05):** they moved up 21 px (south) and 19 px (west), because a grid line ran through "Map #1" and "Map #2". Their arrows did not move.

## Checked
- No tree stands on the longer ledges and field walls of this run; each keeps about 3 px or more from every line, by a measure of the tree shapes.
- F001, F003, F006, F007: nothing changed at those places, except the two Crawlers' Nest names.

## What the checks still report
- `labels`: two exit names over water (`labels-on-sea` in the handoff); Brutus's Field 104 px from its anchor (`brutus-field-label`).
- `leaders`: the two fountain leaders end on ponds. Meant.
- `decor-check`: the keep's fill meets its own wall (meant); the road touches one gate tower for 10 px.

## Unsure
- The arrow stands on the grid line at x 576, as the remark gives that spot. A few px east it would read a little better.
- tree.14 stands far from its place on the game map. The other choice was to leave it out.
- tree.5, tree.6 and tree.14 have only about 1.5 px between crown and road, and 3.5 px to the nearest wall.
- The fountain names keep their leaders, as on the game map, though N-08 names ponds without one.
- 15 trees of the game map are missing for want of room.
''')
