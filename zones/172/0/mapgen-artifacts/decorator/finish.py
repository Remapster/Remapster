import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='small-loop-no-decor']
h.append({"id":"small-loop-no-decor","for":["reviewer"],"applies_to":{"box":[1040,1322,1070,1350]},
"text":"The gap in the west way of the small loop is meant, by the remark small-loop-rocks-closed; the game map draws the way open. No rock is drawn in it: the gap is only about 8 px high, and the two closed ends show that the way is shut."})
open(p,'w').write(json.dumps(h,indent=2)+'\n')
open('out/report.md','w').write('''# Zeruhn Mines, map 172/0, decorator, r0

A run for a regeneration ticket. There were no remarks and no findings for the decorator.

## This run
- The floorplan now closes the west way of the small loop (H-10), by the cartographer's remark small-loop-rocks-closed. Nothing of the decor or the labels lies there.
- The canal still has every point of its shore lines, and the pool still meets its walls. `decor.svg` and `labels.json` are unchanged.
- No rock is drawn in the gap: it is only about 8 px high, and the closed ends say enough. The handoff has a new entry on it.

## On the map, from the last run
- The canal, in the river colour, between its two shore lines, on under the bridge and round the water work. compose fades it at both open ends, as the game map does.
- The pool at the west end of the southwest tunnel, in the pond colour, with a thin edge towards the tunnel.
- The two exit names, the only names the game map prints besides the title. "Korroloka Tunnel" is on one line instead of two, so that it keeps clear of the grid line.

## Left out
- Stairs: the slopes have no treads in the texture, so they are ramps.
- The wheels and beams of the water work, the sheds, crates and rubble of the great chamber, and the shelves in the cells: the game map draws none of them.

## Unsure
- The pool: the game map fills it green, the water data is unsure there.
- The wheels: a possible landmark, but only 6 px wide each. They would crowd the slots.
- The gap in the small loop: a player who knows the game map may wonder at it, as nothing on the map says that rocks lie there.
- The canal and the pool have no name in the files here, so they have no label.
''')
