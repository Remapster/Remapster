import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hut-west':
        e['applies_to']={'box':[826,913,857,943]}
        e['text']=("The beastmen hut against the west wall is hut-west, its eight-sided deck, with hut-west-top, the six-sided top, on it (F008). It lies over wall-2 and wall-15 on purpose, so decor-check names both walls. "
         "Measured from above: the sides at y 915 and 941, the front at x 855. The west end at x 828 is only the mirror of the front: trees hide it, and beams that show between the leaves reach to about x 824. "
         "The top's rim measures about 8 by 5 px; it is drawn 11 by 8 px so that it stays open inside its line. The drawing of 66/3 cannot be seen from this folder: please compare the size of the six-sided hut there. The game map draws the bulge but no hut.")
    if e['id']=='south-court-pool':
        e['text']=("The pool in the south court is a pond (F005). pool-south now has exactly the outline of the cartographer's rounded hole in floor-1, curves included (F007); the preview shows no gap. "
         "The floor covers the outer half of its edge line, so about 1 px of the 2 px shows, evenly all round. Whether that matches 66/5 cannot be seen from this folder. If the hole changes again, pool-south has to follow.")
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F008","reply":"fixed","text":
 "hut-west is now the whole deck, one closed eight-sided shape on the points you give, and hut-west-top is the six-sided top on it, its middle at 841.5,928 and its long side east to west, both with the paper colour inside. The front stays at x 855. In mg view from above, the front, the two long sides and the top's place fit. Two things are not measured from 66/3 or the 3D view: I cannot see the drawing of 66/3 from here, so the top is 11 by 8 px by my own choice (its rim measures about 8 by 5 px, too small to stay open inside its line); and the west end at x 828 is the mirror of the front, as you propose, since trees hide it. Beams between the leaves reach to about x 824, so the real building may go a little farther into the hill. If the hut on 66/3 has another size, tell me its points and I take them over.",
 "changed":["hut-west","hut-west-top"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, 66/7 Mamool Ja Training Grounds

## r0, regeneration ticket

- **F008, fixed**: the beastmen hut in the north court is drawn whole: the eight-sided deck (hut-west) with the six-sided top on it (hut-west-top). Its front, its sides and the place of the top were checked from above in 3D.
- **The pool** (F007, the cartographer's): pool-south follows the new, rounded hole in the floor exactly. The preview shows no gap and no hard corner.

## As before

- **Landmarks**: the jar with a barred door in the southwest cave.
- **Trees**: five conifers. Those at 1026,828 and 1051,898 are left out, as the stencil has no clear spot within 25 px.
- **Stairs**: none. The ways up to the ledges are grass without steps.
- **Labels**: none. The game map prints only the title, and there are no exits.

## Unsure of

- The size of the six-sided top: 66/3 cannot be seen from this folder. It is drawn 11 by 8 px; its rim measures about 8 by 5 px.
- The west end of the deck: trees hide it. It is the mirror of the front, at x 828; beams reach to about x 824.
- Whether the pool's edge matches 66/5: about 1 px of its 2 px line shows, as the floor covers the outer half.
''')
