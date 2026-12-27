import json
C="cartographer";R="reviewer"
h=[
{"id":"two-trims","for":[C,R],"text":"Draw the map from the cavern trim: all tunnels, chambers, ledges and rock bridges are in it. The lava trim is there only because the data counts the lava as floor people reach, and rock covers part of it. It is no second storey to draw in full.","applies_to":{"box":[192,176,336,352]}},
{"id":"lava-sheet","for":[C,R],"text":"The orange in both pictures is lava, laid in the data as straight square sheets that run on inside the rock. Only the lava inside the gorge outline and inside the two pool rims can be seen in the game. The straight edges of the orange are no walls and the orange outside the rock is no floor to draw.","applies_to":{"box":[208,256,336,272]}},
{"id":"gorge-outline","for":[C,R],"text":"The game map draws the gorge as one long open cavern, about x 224 to 320, y 259 to 272. The wall lines miss most of that outline: both ends (x under 240 and over 304) and long parts of the rim have none. The dark rock ring in the cavern picture shows it; take the outline from there. The tunnel openings into it are at about (280, 259), (259, 271) and (276, 271).","applies_to":{"box":[224,258,320,273]}},
{"id":"gorge-ledges","for":[C,R],"text":"In the gorge people walk on narrow ledges along both sides, at about 36 to 42 yalms, and over two narrow rock bridges at x 264 and x 280. The lava lies at 9 yalms, about 27 below. The game map shows neither ledges nor bridges.","applies_to":{"box":[240,259,304,272]}},
{"id":"pools","for":[C,R],"text":"Two chambers have a small lava pool in the floor, about 2 to 3 yalms under it: at about (279, 231) and (248, 342). The game map does not draw them.","applies_to":{"box":[272,224,288,240]}},
{"id":"stray-lines","for":[C],"text":"Lines across the tunnels at (280, 224), (272, 231) and (248, 336) are edges of the lava sheets under the floor, not walls: the ways are open there. The line across the north end at (232, 176) is where the data was cut, at the passage to 63/3.","applies_to":{"box":[240,176,288,340]}},
{"id":"shelves-removed","for":[C,R],"text":"The cavern trim removes the rock shelves high on the gorge walls (50 to 68 yalms). They count as hilltops nobody can reach. The game map does not draw them. No shape the game map draws is removed.","applies_to":{"box":[239,259,305,273]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Lebros Cavern, map 63/7: surveyor, round r0

There was no feedback and there are no findings.

## The trims

- **cavern**: tunnels, chambers, and the ledges and two rock bridges of the gorge. The rock more than 3 yalms over the floor is cut away. 98.98 % of its target shows.
- **lava**: the lava at the bottom of the gorge (9 yalms) and in two chamber pools (27 and 47 yalms). 100 % shows. It is there because the data counts the lava as floor people reach, and ledges, bridges and chamber floors cover part of it.

The cover passes: 99.41 % of the whole floor shows, and no patch of 20 square map units or more is missing.

## Taken out of the count

Only the rock shelves on the gorge walls, 50 to 70 yalms high (107 square map units). They are 14 yalms and more over the ledges, with sheer rock between, so I count them as hilltops nobody can reach.

The lava is not taken out: the style guide pages I have do not list it as "not floor". With one trim that counted the lava, the cover was 91.6 %.

## Unsure

- Is lava floor? If the editors say it is not, the lava trim can go and the lava becomes `notfloor`. I could not check in the game whether people can stand on it.
- The lava sheets run on as squares inside the rock and show round the gorge and the pools. That is a fault of the picture, not floor. An object can only be removed whole, and the lava people see would go with it.
- The wall lines miss most of the gorge's outline, and have a few strays along the edges of the lava sheets. The handoff says where. I tried no tracing settings.
- The outer ends of the ledges (x 240 to 243 and 301 to 304, 41 to 48 yalms) are steep, and may not be reachable. The data counts them as floor, so they stay.
''')
