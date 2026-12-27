import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='gallery-drop']
h.append({"id":"gallery-drop","for":["reviewer"],"applies_to":{"box":[1008,1049,1106,1080]},"text":"The red arrow drop.gallery came with the original's change on master and is kept as it is. The drop is here too: the gallery floor is at 16 yalm, the garden at about 0. Wooden shields stand along the edge, with gaps between them in the 3D view. Whether a player fits through the gaps was not tested; the table lists no difference here."})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Castle Oztroja [S], map 99/6, round r0 (regeneration ticket)

No remarks and no findings were open. decor.svg and labels.json are unchanged from what this run placed.

## Checked and kept

- The red one-way arrow from the gallery down into the garden (H-8 to I-8), which is not in the last run's report. The drop is about 16 yalm here too, and its anchor lies on the gallery's edge.
- The tower over the pool: paper fill inside the octagon, and the pond stops at it.
- Pond and shore: they fit the drawing. The palms stay where the original has them.
- The west walkway and chamber: plain floor. The low dais in the chamber is left out as too small.
- No stairs: the bridge has no lines across it in the texture.
- No labels: the game map prints no names here, and there are no exits.

decor-check reports nothing.

## Unsure

- Wooden shields stand along the edge where the arrow crosses. The 3D view shows gaps between them; whether a player fits through was not tested.
- The large palm south of the pool (palm.7) is drawn about 18 px north of where the texture shows it. It is the original's and was left alone; at its true place it would lie under the arrow.
- Whether the dais in the west chamber should be drawn. If its twin on 99/5 has one, it should be here too.
- The game map shows a small round island with a faint way east, not the deck, its three spurs and the tower. The drawing follows the game's data.
''')
