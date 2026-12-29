import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"M-10":"far east island pale and without floor; clean","M-11":"south island 5 likewise; clean"})
d["summary"]="Only the land people walk on from this map has floor and full lines now; the 15 islands of map 30/2 stand back as pale outlines, and the pit has its rock. One small thing is left: islet-west is drawn in a lighter, thinner line than the other islands. The exits still wait for the editors."
d["changes"]=[
{"id":"F005","status":"open","why":"exits.json is still empty and the two zone markers are still off the floor; the editors have to decide"},
{"id":"F006","status":"fixed","why":"all 15 floor shapes are gone and the 16 walls are at half opacity, with their outlines unmoved. The islet-west the cartographer did not find is the decorator's, in decor.svg"},
{"id":"F007","status":"fixed","why":"wall-2 has the rock as a second closed ring, about 28 px across at (1344, 1119), with brown all round it, as on the game map"}]
d["new"]=[{"role":"decorator","cell":"C-7/d4","box":[408,932,478,1023],"ids":["islet-west"],"severity":"low","category":"design",
"title":"islet-west has a lighter line than the other islands",
"text":"The 15 islands of map 30/2 are now pale outlines in the walls' ink, about 3 px wide at half opacity. islet-west is the same kind of thing beside them, but it is drawn in the lighter brown of rm-s-decoration, 2 px wide at half opacity, so it nearly fades into the paper and reads as something else. One kind of thing has one style (Z-01). Give it the look of wall-34 next to it, for instance with the class rm-s-wall, and keep data-unreached=\"1\" and its shape and place. Also in: C-8, D-7, D-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 after the zone review, map 30/1

All 36 cells of this review looked at. F006 and F007 are fixed. One new finding, low: islet-west has a lighter line than the other islands.

## For the editors

- **F005, exits.** Two zone markers (zones 31 and 25) stand off the floor and exits.json is empty. Are they exits of this map, and where do they belong?

## Unsure

- **islet-west.** The zone review called it right as it was. It stands out only now that the islands beside it are pale too.
- **wall-44, the piece at (1330, 1240).** The handoff sunken-land says it lies far below the big island. The height map shows its top at about 7 yalms, above the floor. It has no walkable floor, so the pale outline is right all the same.
- **North-east scrap** at (1508, 868), about 175 square yalms at the data's edge, is still left out, as nothing leads to it.

## The tools' lists

- **lint**: 11 loose ends, all open ends in the north where the data stops.
- **reach**: 6 islands, all meant.
- **drops**: 128 beside walked floor, as in the last review.
""")
