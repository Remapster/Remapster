import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The corner slabs of both broken halls now have their ledges and laid floor, and nothing else moved. All exits, the passage and the side ways are open, and the map is clean."
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"ledge-7 and ledge-8 run along the slabs' north edges as in the texture, with laid floor behind them, the same in both halls. Joining the next slab's ledge instead of turning down to the south wall is right: the rubble between the two rises as well, and a notch there would be too small to draw."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 208/1

All 15 cells looked at. F001 is fixed in both halls. No new finding, none open.

## Unsure

- Tone by height. Floors from -9.8 to 20 yalm have nearly the same colour. That is mapgen's own scale (one step is 15 yalm, no points are set), so it is no finding.
- The way past the passage to 208/2 is a guess of the cartographer. Seen from above in 3D the tunnel runs on south there and bends a little; I did not compare it with the drawing of map 208/2.

## Flagged by the tools and fine

- reach: the eight islands are the tops of broken slabs, two of them new with the ledges of F001. People can only drop off them, as the handoffs say.
- drops: those I looked at in r0 are rubble slopes, the feet of walls, small boulders, or floor past the zone lines that is not drawn.
- lint and doors: nothing found.
""")
