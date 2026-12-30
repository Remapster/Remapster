import json
P='out/handoff.json'; h=json.load(open(P)); h=[e for e in h if e['id']!='north-wall-kink']
for e in h:
    if e['id']=='terraces-climbed':
        e['text']="reach calls this terrace an island, as it knows no climbs. The two-way arrows of the remark climbs-two-way-arrows cross its ledges at (912, 789), (976, 821) and (944, 884). No one-way arrow is drawn: the drops without a way back in stops.geojson end on ground that has such a climb."
    if e['id']=='south-terrace-climbed':
        e['text']="The same for this low strip: two-way arrows at (1160, 1388) and (1190, 1340)."
    if e['id']=='trees-shorter':
        e['id']='trees-bare'
        e['text']="The trees are tree-bare-3 only, as the ticket asks for this map, so the same stencil stands side by side; they differ in size and are mirrored. They stand where the game map has them, but in the pairs and groups of three their feet are moved by up to 16 px, to about 30 px apart (L-07), so that the boughs do not tangle."
json.dump(h,open(P,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, Morimar Basalt Fields (265/0), r0 of the regeneration

## Changed

- **climbs-two-way-arrows** (Bev): done. Eight red two-way arrows, size 0.65, at the places and in the directions the remark gives. Each crosses its ledge with one head on each level. No rope or vine. The ledge lines are not cut; they only fade under the arrow's light border, as E-09 has it.
- **Ticket #277, bare trees**: done. All 34 conifers are now `tree-bare-3`, the variant the ticket names for this map. Single trees kept their place. In the pairs and groups of three the feet moved by up to 16 px, because the taller trees tangled there.

## Kept

- 11 ponds, 20 rocks and the two exit labels, Moh Gates and Woh Gates.
- The arena in E-5 is new in the floorplan. It gets no arrow, exit or name: no file here gives a name to place there.

## Unsure

- The arrow at I-10 (1190, 1340) has its left head about 2 px from the next wall. It stands exactly where the remark puts it.
- No one-way arrows are drawn. The data has drops without a way back, but its walker knows no climbs, and the ground below has one. Not tried in the game.
- The rock at the north-west pond stands for a small cone with lava, and covers a short piece of the ledge.
- The seven crossings of the lava cracks may be closed by colonization rieves for a time. They have no marker; the cartographer asks the editor about it.
""")
