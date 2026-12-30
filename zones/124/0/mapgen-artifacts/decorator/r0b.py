import json
p='out/labels.json'; d=json.load(open(p)); L={l['id'][-4:]:l for l in d['labels']}
def mv(k,off,why=None):
    L[k]['label']['offset']=off
    if why: L[k]['note']+='; '+why
mv('z3ge',[-50,81]); mv('z3g8',[-136,-40])
mv('z3ga',[80,-12],'moved 12 px up, so that the line with the map number stands clear of the wood')
mv('z3gi',[80,-27],'moved 5 px up, so that the line with the map numbers stands clear of the wood')
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p)); H={e['id']:e for e in h}
H['shared-exit-arrows']['text']="Three pairs of exits to one zone share a label (E-05), and a label holds one arrow only. The lower road to Yuhtunga Jungle, at (608, 912), now has its own arrow, drawn by hand as the remark second-yuhtunga-arrow asks. The roads that end at (1030, 1432) and (1336, 1126) have none; no remark asks for one, and the game map draws none there."
H['shared-exit-arrows']['applies_to']={'box':[536,900,650,950]}
H['temple-lower-stairs']['text']+=" Their broken edges have the small red arrows of temple-one-way."
h+= [{"id":"exit-names-moved","for":["reviewer"],"text":"Five exit names moved so that the line with the map number stands clear (N-05, N-06). Ifrit's Cauldron in the west moved most: it stood on the foot of Mount Yuhtunga, and its number on the grid line at y 704. Its arrow is 80 px long, to stay near the name. The name south of the southern temple is on one line now, as two lines and the number do not fit between the grid lines there."},
{"id":"woods-tree-jungle","for":["reviewer"],"text":"The woods and the ten single trees are tree-jungle (jungle-trees), outlines and places as before. Compose fits fewer of these larger trees between the walls: the small wood at (900, 1310) shows a single tree. One tree of the wood at (790, 1040) stands behind the palm there. The remark says that the areas stay, so I did not change them.","applies_to":{"box":[770,1005,935,1340]}}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Yhoator Jungle, 124/0, decorator, r0

A run for a regeneration ticket. No findings were open. Water, Mount Yuhtunga, stairs and wood outlines are as they were.

## Remarks

- jungle-trees: the 14 woods and the ten single trees are tree-jungle, in the same areas and places. The three palms stay.
- second-yuhtunga-arrow: the lower road to Yuhtunga Jungle has its own arrow, drawn as the remark says. The upper road is unchanged.
- temple-one-way: a small red arrow crosses each broken stair, west in the eastern temple, north in the southern one, at 0.35 of the full size. The tails end short of the inner walls.

## Exit names with a map number

- Ifrit's Cauldron, west: 56 px left and 20 px up, off Mount Yuhtunga and the grid line; its arrow is 80 px long, not 60.
- Ifrit's Cauldron, east: 12 px up, away from the wood.
- Temple of Uggalepih, east: 5 px up, away from the wood.
- Temple of Uggalepih, south: on one line, 27 px left and 10 px down, off the grid line.
- Temple of Uggalepih, south-east: 8 px up, off the grid line.

## Unsure

- The new trees are larger than the old ones in a wood, so small woods look thin: the one at (900, 1310) shows a single tree. Larger areas would help, but the remark keeps them.
- One tree stands behind the palm at (815, 1064).
- The second roads at (1030, 1432) and (1336, 1126) to the Temple of Uggalepih still have no arrow of their own.
''')
