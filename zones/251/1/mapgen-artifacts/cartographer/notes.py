import json
D,R=['decorator'],['reviewer'];B=D+R
e=lambda i,f,b,t,**k:dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
json.dump([
e('shrine-water',B,[973,463,1075,630],'The band between the outer wall and the shrine floor is water, green on the game map. It has no floor in the drawing on purpose. Both its edges are drawn as walls, since the game map draws them as strongly as the rest.'),
e('gate-tops',B,[986,800,1062,1184],'The tops of the two gates (18.2 yalms) are floor-L1 with solid edges. The way runs on under each at 12.3, dashed, and is open from end to end: the lines across it are the edges of the gate tops, not walls. The game map draws only the edge towards the middle of the hall; the other edge is added so that the top reads as a bridge. I saw no way up to them.'),
e('gate-arms',B,[986,712,1062,1272],'The four long lines beside the way are the outer sides of the gates\' arms. They end in the open on purpose and have no floor, as on the game map, where they fade out. In the preview of the cartographer their ends are square, not tapered.'),
e('dais',B,[1000,490,1048,550],'Round platform about 2 yalms above the shrine floor, open to the south at its steps. The two short lines are the sides of these steps.'),
e('statue-bases',B,[1015,951,1033,1034],'Two bases between the stairs, at y 953 to 966 and 1018 to 1031, drawn as three-sided ledges: their tops join the round platform. The game map shows a small closed box at each, y 954 to 975 and 1010 to 1031; a landmark can go there.'),
e('stairs',D,[1001,533,1047,1540],'Stairs seen in the texture map, all left as plain floor. x 1019 to 1029: y 534 to 546. Full width of the floor: y 606 to 622 (curved), 664 to 764 (long flight), 866 to 876, 1108 to 1118. On both sides of each statue base, x 1007 to 1016 and 1032 to 1041: y 955 to 967 and 1017 to 1029. In the south hall, x 1014 to 1034: y 1238 to 1256, 1264 to 1282, 1366 to 1384, 1392 to 1410, 1494 to 1512, 1520 to 1538.'),
e('exit-position',B,[1001,1556,1047,1704],'The data puts the zone line at y 1568, but floor goes on to y 1707 and the game map draws the hall to y 1644. The hall ends at 1644 as there, and the way past it fades out below. The exit is marked as not covered, as the game map draws its sides solid.'),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Cartographer's report, Hall of the Gods (251/1), r0

No remarks and no findings were open.

## Drawn
- One built way from the exit to the shrine, mirrored at x 1024, as the data is nearly the same on both sides.
- The tops of both gates on level 1, with the way dashed under them. The way through each gate, and door _6z0, are open.
- The shrine: outer wall, floor edge at the water, and the round platform with its steps left open.

## Moved or left out on purpose
- The scalloped sides of the south hall are ruled straight, as on the game map. The scallops are about 1.5 yalms deep, so this is at the limit of W-07.
- The three pairs of dark recesses there (y 1325, 1450, 1580) and the four wall posts in the shrine's water (y 559, 598) are left out: the game map has none.
- The black planes, pillars and statue bases beside the way are left out: nobody reaches them and the game map has none.
- The diamonds and strokes of the gates trim are left out: they are cut ceilings. The drops report lists them.
- The floor the brief lists behind door _6z0 is the west half of the north gate's top, so it is no room.

## Unsure
- The gate tops: the edge away from the middle of the hall is not on the game map. Whether anyone can get up there I could not tell; I saw no way.
- The ends of the gate arms are square in my preview, where the game map fades them.
- The zone line lies at y 1568 in the data, well inside the hall the game map draws. I followed the game map.
- The water's edges are full walls, not the thinner water edge.

## Checks
- reach and doors: OK. lint names 10 loose ends: the gate arms, the platform's steps and the two statue bases, all meant.
- drops: I read the 40 tallest beside walked floor and the list elsewhere; those are cut ceilings of the gates trim, or things left out above. Nine more of 1.2 yalm or less I did not look at one by one.
''')
