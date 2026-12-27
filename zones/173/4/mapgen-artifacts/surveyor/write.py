import json
p='out/handoff.json'; d={e['id']:e for e in json.load(open(p))}
d['wall-burrows']['text']="Sixteen small burrows open high in the chamber walls (2 to 10 yalm up), above head height in the 3D views. The game map does not draw them, and they are marked notfloor. Black scraps of four remain in the picture, at about (231,222), (236,223), (286,227) and (238,299): draw no floor, hole or wall for them."
d['chasm'].update({'for':['cartographer','decorator','reviewer'],'text':"Two pits lie across the middle of the big chamber, at about (256,234) and (256,246), with a rock bridge between them and floor past them at the outer sides. Their bottom is about 7 yalm down and nobody walks there. They are holes, not pools: the data flags the bottom as water, but the 3D view shows dark rock and no water. The game map draws them as two filled bars. The black pieces at (255,225) and (257,255) are the cleft running on under the rock: no floor and no hole there."})
d['pools'].update({'for':['cartographer','decorator','reviewer'],'text':"The soft dark patches along the walls and in the chambers are shallow hollows, 1.5 yalm below the zero height, with a flat, dark, blue-green bottom that reads as water in the 3D view. The brief lists them as water; the data does not count their bottom as reached floor. They are not deep pits like the two in the big chamber. The game map shows only the one at the south end."})
d['open-ends'].update({'for':['cartographer','decorator','reviewer'],'text':"The two straight cuts are passages to other maps of this zone, not walls and not exits to another zone: (160,240) goes on north to map 173/2, (288,208) north to map 173/1. The geometry of the whole zone shows both tunnels running on past the cut, to about (160,222) and (288,190), and the game map draws them on too. An earlier note that no geometry stands behind them is wrong. Leave both ends open."})
json.dump(list(d.values()),open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Korroloka Tunnel, map 173/4: survey

One trim, `tunnel`: all the floor is level 0 and no walkway crosses over another. `trim.json` is unchanged from the last run; it still does what the style guide of today asks of the survey.

- `cut` 3 yalm over the floor takes off the cave ceiling. It removes no shape the game map draws.
- 16 `notfloor` boxes, one for each small burrow high in the chamber walls. They take about 108 square map units out of the count. The 3D views from the floor of the big and the south chamber show the mouths there above head height, with steep rock under them.

Cover, run again: passed. Trim 99.3%, whole floor 98.5%, and no patch of 20 square map units or more is missing from the picture.

Remarks: none. Findings for the surveyor: none.

Changed in `handoff.json`, for the regeneration ticket:
- `open-ends`: the two straight cuts are passages to 173/2 and 173/1. The zone's geometry goes on behind both; the older notes said there was none.
- `chasm`: the two pits are holes with a rock bottom about 7 yalm down. The data flags them as water, but none shows in the 3D view.
- `pools`: kept apart from the pits: shallow, 1.5 yalm down, and dark as water.

Wall lines: the defaults. The preview gives 17 lines, 3843 px. `reach_yalm` 4 gave 15 lines and 15 px less, so it was not saved.

Unsure of:
- Whether the shallow pools are water in the game or only dark hollows. The data and their colour say water; the game map shows only the south one.
- The burrows of the west chamber were not looked at in 3D this time; the last run judged them the same.
- Scraps of four burrows still show in the picture. They have no wall lines.
- Wall lines round the pools of the south chamber are incomplete.
- Whether the coral shelves can be stood on in the game. They are kept as floor.
""")
