import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='short-banks']
both=["decorator","reviewer"]
h+=[
{"id":"long-banks","for":both,"text":"Five rock banks in the open are now one ledge line each, as bank-j7-whole, bank-j8-whole, bank-h8-whole, bank-e9-whole and bank-f6-whole ask: wall-6, ledge-t0541c, ledge-tf4a77, ledge-t7b5a6 and wall-10. They take the place of the short strokes, and these remarks replace the rule of F004 and F005 there. The first four end in the open on purpose: people walk round both ends. Keep stencils off the lines and off the ground at their ends."},
{"id":"hill-road-closed","for":both,"applies_to":{"box":[726,730,866,795]},"text":"wall-10 shuts the hill road in F-6 from wall to wall, as bank-f6-whole asks. The way to the Maze of Shakrami goes round the north of the mountain, from (860, 790) by (840, 770) and (810, 742) to (775, 740). Keep that way clear of stencils and labels."},
{"id":"headland-closed-off","for":both,"applies_to":{"box":[784,1080,928,1220]},"text":"Nobody gets onto the headland in G-9 (headland-closed). wall-64, the small rock wall-57 and wall-65 together shut it off, from (901, 1110) to (924, 1136). Its inland lines wall-t75e73.1, wall-t0a180 and wall-t47443 are paler (data-unreached); the cliffs over the beaches keep full strength and the floor stays. The row is rocks and palms in the game: a rock or palm there explains the wall. The brief still lists drops from this headland to the beaches, such as (836, 1166), (808, 1221) and (918, 1134): nobody can stand at their top, so they need no red arrow."},
{"id":"headland-reach","for":["reviewer"],"applies_to":{"box":[784,1080,928,1220]},"text":"svgq.py reach does not name the headland as an island, because it counts the covered ways' sides as edges of an upper floor that split nothing. In the game the ways run about 17 yalm below it and do not lead up."},
]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
