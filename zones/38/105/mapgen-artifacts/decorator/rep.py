import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='fewer-trees-than-the-data':
        e['text']=e['text'].replace('37 are drawn','38 are drawn').replace('up to about 30 px','up to about 32 px')
        assert '38 are' in e['text']
h.append({"id":"net-marks-as-placed","for":["reviewer"],"text":"decorator:mesh-marks-at-edges: the 26 net marks stand exactly as the remark lists them (cell, foot, stencil, degrees, mirrored). Small gaps between a mark's end and the shore come from straight feet on a bent edge, and are meant.","applies_to":{"box":[314,518,1697,1528]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F001","reply":"fixed","text":"One rm-rock for the pair, its foot at (529, 1243). It ends at x 543, clear of bones-west-limbs.","changed":["rock-529-1243"]},
{"id":"F002","reply":"fixed","text":"One rm-tree, its foot at (1224, 1455), for the tree at (1224, 1423). It stands 32 px further south, as its crown would otherwise lie on bones-south-limbs or the rim. A second one for (1191, 1425) does not fit: its crown would cover bones-south-spine.","changed":["tree-1224-1455"]},
{"id":"F003","reply":"fixed","text":"All four alike: the edge of the base is now rm-s-decoration, the slanted wings stay dark, and each pier has a short dark corner. The sides read as open. Checked against the 3D view of the south arch.","changed":[f"arch-{n}{s}" for n in("north","east","west","south") for s in("","-piers")]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Apollyon, map 38/105: decorator, r0 of the regeneration

## Changed in this run
- F001: one rock for the pair south of the west mound, at (529, 1243).
- F002: one tree in the south leg of the south field, at (1224, 1455), 32 px south of its true place. A second one does not fit beside the bones.
- F003: the four arches have a light base edge, dark wings and a short dark corner at each pier, so their sides read as open.

## The remarks
- `decorator:mesh-marks-at-edges`: done. The 26 net marks were already in the files. I compared each with the list: place, stencil, angle and mirroring all agree, and each foot is within 3 px of the edge line. I changed none.
- `decorator:wood-round-the-arena`: nothing to draw. The earlier run looked at all four fields and found loose groups of trees on open floor, no wood round the rim. The two 3D views of this run, both on the south field, show the same there.

## As before
- The three giant skeletons, 38 trees in all and 5 rocks.
- No water, stairs or one-way arrows: the data shows none.
- `labels.json` stays empty: there is no game map, and no file here names a place on this map. The one exit in the brief is a spot inside the zone, with no label in `exits.json`.

## Unsure
- Trees: the data has 77, and 38 are drawn, moved by up to about 32 px. More would crowd the fields.
- The green and the grey trees have the same stencil, so the map does not show which are green.
- The two grass mounds are not marked. Their trees stand there.
- How people get from one field to the next is not in the data, so nothing shows it.
''')
