import json
p='out/handoff.json'; d=[e for e in json.load(open(p)) if e['id']!='two-pits']
d+=[{"id":"two-pits","for":["decorator","reviewer"],"applies_to":{"box":[998,826,1050,870]},
"text":"The two long boxes beside the hall's stair are pits (W-12, data-pit): dry tiled wells about 5 yalms under the hall floor, behind a railing, with no walkable floor in the data. compose fills them. A pillar stands in each; it is not drawn."},
{"id":"quadrangle-pits","for":["decorator","reviewer"],"applies_to":{"box":[950,1066,1101,1238]},
"text":"The five openings between the walks of the Quadrangle are pits (W-12, data-pit): walks close them in on all sides, their walls go down and end in open air, and no floor lies below. The game map shades them only like the land outside, so the brown fill is a known difference from it. The top of a tall pillar, about 0.7 yalm under the court, stands in the north-east one at (1075-1095, 1058-1085); it is not drawn, and the fill covers its place."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Ru'Lude Gardens, map 243/0, round r0

This run is for the regeneration ticket on the pit fill (W-12). There was no feedback and no open finding. The last drawing stays, apart from the pits.

## Changed: seven pits, marked for compose to fill

- The two wells beside the big stair in the audience hall (wall-tab76d, wall-te738f). Seen in 3D they have a dry tiled bottom about 5 yalms under the hall floor, a railing round them and no walkable floor.
- The five openings between the walks of the Quadrangle (wall-td8cb5, wall-t2fd3c, wall-tdad63, wall-t100de, wall-tb3fdd). Their walls go down and end in open air, with no floor below.
- Four of these five had an outline made of pieces of several walls. Each is now one closed line on the same course. The pieces it took over were cut from wall-td8250, wall-td7e3b and wall-td693a. No line on the map moved, and no floor changed.

## Left as it was

- The gap between the lower auction court and the west plaza (858-907, 1104-1139) and the one west of the lifts (1142-1162, 1206-1283) are open to the land outside, so they are no pits.
- The ticket's hollow at D-5 is on map 166, not here.
- F003 to F007, F011 and F012: their lines are untouched, apart from wall-td8250 and its neighbours named above.
- Buildings the game map fills with gold have no outline and no door gap (R-06). `svgq doors` and `svgq reach` therefore still name doors _6ra to _6re and those floors.
- The oval ends at the hall instead of crossing the way. Three walls end free, as in the game.

## Unsure

- Whether the editors want the five Quadrangle openings brown. W-12 fits them as written, but the game map gives them the tone of the land outside, and the same open air lies round the whole city. To undo it, take `data-pit` off those five lines.
- Whether the pillar top in the north-east opening should show in the fill.
- That nobody can get into the wells or openings comes from the data and the 3D view. It was not tried in the game.
""")
