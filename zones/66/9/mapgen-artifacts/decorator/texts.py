import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='trees-on-trunks':
        e['for']=['reviewer','cartographer']
        e['applies_to']['box']=[892,866,1168,1239]
        e['text']="Six conifer stencils stand on the six trunks of the floorplan. The trees are real, very large evergreens in the yards; the game map does not draw them. All have 90 % of the stencil's size. For F002 tree-1, tree-2, tree-3 and tree-6 stand on the moved trunk outlines wall-9, wall-10, wall-11 and wall-14, so up to about 23 px beside their true place, on purpose. tree-4 went 4 px down and its foot is still inside wall-12, which need not move. tree-5 has not moved. Each tree is now at least 2 px clear of every line but its own trunk outline. No outline has to follow any further."
    if e['id']=='hut-drawn':
        e['text']="The hut is drawn for remark hut-on-deck-h8: long front, round tower with its chimney, and the wooden deck at its east end. The remark wants it as on 66/3 and 66/7, but those drawings are not in this sandbox, so the shape comes from this map's texture and 3D view only and was NOT compared with them. Please compare; if they differ, send me the shapes of the hut from one of them. The hut lies over the cliff wall wall-4 on purpose (decor-check names it): it stands on stilts in front of the cliff and hides that piece. The terrace way runs on under the deck. For F001 only the deck's west side is left, at x 1079, as a faint line (rm-s-slope, 40 %), no stronger than the edges of the corner planks: it is no wall. The deck's front is ledge-150, and its east end is the plank edge at x 1100. The small stall below the hut is still not drawn: no remark asks for it."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F002","reply":"fixed","text":"The trees stand on the moved trunk outlines: tree-1 at 907,915, tree-2 at 1153,915, tree-3 at 1148,967, tree-6 at 955,1234. tree-4 went 4 px down to 1023,978, with its foot still inside its outline. tree-5 was clear and stays. Measured against drawing.svg with the width of the lines, every tree is at least 2 px clear of every line but its own outline; tree-3 is as clear of the outline of tree-2 above it. Size unchanged, no tree left out.","changed":["tree-1","tree-2","tree-3","tree-4","tree-6"]},
{"id":"F001","reply":"fixed","text":"The solid sides are gone. The west side at x 1079 is now a faint line, 2 px at 40 %, thinner than the plank edges and about as pale. The east side at x 1097 is left out: it ran about 1 px beside the plank edge at x 1100 and the two made one thick bar; the deck ends about there in the texture. The front is left out too, as it lay on ledge-150. The reach check no longer names the strip at (1079,1062) as closed by ink. hut-body, hut-dome and hut-chimney are as they were.","changed":["hut-deck"]}
],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 66/9, round r0

The ticket asks for trees and a deck that no longer hide the way. The run of 2026-12-31 had moved none of the trees in my files; the cartographer had moved four trunk outlines.

## Findings

- F002: fixed. Trees 1, 2, 3 and 6 stand on the moved trunk outlines, and tree 4 is 4 px further down. Every tree is at least 2 px clear of every line but its own trunk outline. None had to be left out.
- F001: fixed. Of the deck only its west side is left, as a faint line no stronger than the plank edges. Its east side is the plank edge right beside it, its front the ledge.

## Remarks

- hut-on-deck-h8: the hut stays as drawn, with a fainter deck. Its comparison with 66/3 and 66/7 is still open, as their drawings are not in my folder.

## Kept from the last run

- The pool in the room at the north end (I-5), as a pond, and tree 5.
- No labels: the game map prints only its title, and there are no exits.
- No stairs and no one-way arrows: the slopes are ramps, and ramps lead back up from the ledges.
- The small stall below the hut is not drawn: the game map does not show it and no remark asks for it.

## Unsure of

- Whether the hut looks the same as on 66/3 and 66/7. Someone who can see all three maps has to compare them.
- Whether the one faint line still says "deck". If not, it can go: the hut reads without it.
- Trees 2 and 3 now stand close, one above the other. They do not touch.
- The hut covers a piece of the cliff wall, on purpose. decor-check names it.
''')
