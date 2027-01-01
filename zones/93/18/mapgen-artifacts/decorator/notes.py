import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='lift-only':
        e['text']="The lift in the north of the hall, its deck and two ramps, is all there is in decor.svg, with the only label (F002). The game map draws no water, landmark or name here. The platform at 1012-1044, 1017-1033 carries an open crane and is no lift. The crane, the spoil heap, the shed and the lean-to stay out (T-06). There are no exits, and passages have no label (E-04)."
    if e['id']=='lift-same-drawing':
        e['text']="For ticket-2026-12-31: the lift has no fill now, so the floor shows through, and a ramp at each end. The remark goes before the paper colour of L-01. Deck: 978-1008 by 956-970, its top edge 1 px south of the true one to keep clear of the pillar. Ramps: elevator-ramp-west, 973-978 by 958-967, and elevator-ramp-east, 1008-1013 by 958-967, in the thinner brown line; each is drawn up to 1 px longer than in the texture so that some floor shows inside. The shaft in the middle is left out. This sandbox does not show 93/2 or 93/10, so please compare the line of the ramps and the label type with them (Z-01)."
    if e['id']=='shelves-no-arrow':
        e['text']="The ledges of the four rock shelves, ledge-1 to ledge-4, have no one-way arrow (E-09): nobody gets onto a shelf, so nobody drops from it. In an earlier run I sampled 14 lines down from each shelf on the height map: each has a stretch of 53 to 73 degrees, over the 50 degree limit of the floor data. walkable.geojson joins the shelves to the hall all the same, and this was not tried in the game. The new ledges of the terraces below, ledge-5 to ledge-8, have none either: by the cartographer's handoff lower-terraces a slope in the same hall leads back up. If people can get onto the shelves, ledge-1 to ledge-4 need another look."
json.dump(h,open(p,'w'),indent=1)
