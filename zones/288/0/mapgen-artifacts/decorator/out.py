import json
h=[
{"id":"no-names","for":["reviewer"],"text":"The game map prints no place names besides its title, and the brief lists no exits. labels.json is empty on purpose. The area names in the drawing (North glade and so on) are working names, not names from the game.","applies_to":{"box":[540,540,1600,1640]}},
{"id":"trees","for":["reviewer"],"text":"One conifer stands at each of the 20 trees the game map draws with a clear crown, its foot in the bite of the wall. The game map's crowns are over twice as tall; the stencil keeps its own size (L-06). Three more stand in the closed rings at (1011, 1044), (851, 1324) and (884, 1363), where the game map shows only a trunk, to say why the floor has a gap (L-03). The other bites, where the game map shows a bare trunk without a clear crown, have no tree: they would crowd the narrow ways.","applies_to":{"box":[540,540,1440,1640]}},
{"id":"great-tree","for":["reviewer"],"text":"The game map does not draw this tree. Its trunk is some 80 px across in the data, far larger than any other, and people see it from the whole clearing. It is drawn as a landmark: the outline of the trunk with one conifer in it. The north, east and south sides are traced from the texture map; the west side is hidden by the ground there and is estimated.","applies_to":{"box":[1500,1140,1592,1246]}},
{"id":"pits-no-water","for":["reviewer"],"text":"The brief lists water in the four pits, and very small spots of it elsewhere. None shows on the game map, and the surveyor saw none in 3D in the pits. No water is drawn. The pits have only the fill that compose gives them.","applies_to":{"box":[646,1028,1210,1274]}}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Escha - Zi'Tah, map 288/0, decorator, r0

There were no remarks and no findings.

## Drawn
- 20 conifers where the game map draws a tree with a clear crown, and 3 in the closed rings on the floor.
- The great tree east of the east clearing, as a landmark. It is in the data, not on the game map.
- No water: the game map shows none. No stairs, exits or labels: the game map prints no place names, and the brief lists no exits.

## Unsure
- The great tree is an addition. The west side of its trunk is estimated, as the ground hides it.
- The game map also shows many bare trunks without a clear crown. They stay as bites in the wall, without a tree.
- The brief lists water in the four pits and in very small spots. I left all of it out.
""")
