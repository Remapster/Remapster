import json
def dump(p,d): open(p,'w',encoding='utf-8').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
dump('out/replies.json',[{"id":"F003","reply":"fixed","text":"The feet of the three pairs now stand 38 to 39 px apart, at the x the remark tree-pairs-apart gives: tree-14 at 1279 and tree-15 at 1317, tree-18 still at 1380 and tree-19 at 1419, tree-28 at 487 and tree-29 at 526. In the preview the lowest boughs no longer touch. Size, height on the map and mirroring are as before.","changed":["tree-14","tree-15","tree-19","tree-28","tree-29"]}])
h=json.load(open('out/handoff.json',encoding='utf-8'))
for e in h:
    if e['id']=='trees-bare':
        e['text']="The trees are tree-bare-3 only, as an earlier ticket asks for this map, so the same stencil stands side by side; they differ in size and are mirrored. They stand about where the game map has them, but in the pairs and groups of three their feet are moved so that the boughs do not tangle (L-07). Three pairs stand 38 to 39 px apart, by the remark tree-pairs-apart."
h.append({"applies_to":{"box":[978,614,1018,654]},"for":["reviewer"],"id":"teleport-no-name","text":"The teleport at (998, 634) has no name on purpose, by the remark teleport-name: people only arrive there from Moh Gates (N-02)."})
dump('out/handoff.json',h)
open('out/report.md','w',encoding='utf-8').write("""# Decorator, Morimar Basalt Fields (265/0), r0 of the regeneration of 2026-12-31

## Changed

- **tree-pairs-apart** (Bev), **ticket-2026-12-31** (Bev) and finding **F003**: done. The trunks stand at the x the remark gives, 38 to 39 px apart: tree-14 at 1279 and tree-15 at 1317 (J-9); tree-18 still at 1380 and tree-19 at 1419 (K-11, K-12); tree-28 at 487 and tree-29 at 526 (D-6, D-7). Only x changed. In the preview the boughs no longer touch.

## Kept

- **teleport-name** (Bev): no name at the teleport in H-5, as people only arrive there. This also answers the question in ticket-2026-12-31. Nothing had to change.
- **climbs-two-way-arrows** (Bev): the eight arrows were there already and are unchanged.
- All other trees, the ponds, the rocks and the two exit labels.

## Unsure

Nothing new. Still open from the last run:

- The arrow at I-10 (1190, 1340) has its left head about 2 px from the next wall. It stands exactly where the remark puts it.
- No one-way arrows are drawn. The drops without a way back in the data either lead into the south-east strip, which has climbs its walker does not know, or are banks of about 2 yalms at the ponds. Whether a player who steps into a pond gets out again was not tried in the game.
- The rock at the north-west pond stands for a small cone with lava, and covers a short piece of the ledge.
- The seven crossings of the lava cracks may be closed by colonization rieves for a time. They have no marker; the cartographer asked the editor about it in the last run.
""")
