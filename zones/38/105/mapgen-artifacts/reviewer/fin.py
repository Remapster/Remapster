import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"I-11":"bones on their spots; the tree at (1191, 1425) is not drawn, raised with J-11","J-11":"rim right; the tree at (1224, 1423) is not drawn, raised","J-12":"south-east tongue closed at its tip, clean"})
d["summary"]="Four closed fields whose rims follow the ground, with arches, giant bones, rocks and trees on their true spots. No way is shut or open by mistake. Three blemishes are left, all for the decorator."
d["remarks"]={"decorator:wood-round-the-arena":"followed: the 3D views show loose groups of trees on the open ground and only empty air beyond the rims, so there is no wood to draw"}
d["new"]=[
{"role":"decorator","cell":"D-10/c1","box":[518,1235,539,1246],"ids":[],"severity":"low","category":"missing","title":"The rock pair south of the west mound is not drawn",
 "text":"Two rocks stand side by side at (534, 1241) and (520, 1237), named in the cartographer's handoff rocks. The larger is about 10 px wide and over 2.5 yalms high, about as wide as the rock at (1209, 1312) that has its stencil, and people walk round it. The other four rocks of that handoff are drawn. Right: one rm-rock for the pair, near (530, 1241), clear of bones-west-limbs, which begins at x 550."},
{"role":"decorator","cell":"J-11/a3","box":[1185,1419,1231,1429],"ids":[],"severity":"low","category":"missing","title":"The two trees in the south leg of the south field are not drawn",
 "text":"The data has trees at (1191, 1425) and (1224, 1423), and the 3D view shows them as the only trees of this leg. The map has none within 110 px, so the leg looks bare, while every other group has at least one tree. Right: one or two rm-tree near there, clear of bones-south-limbs, bones-south-spine and the rim. If none fits, say so. Also in: I-11."},
{"role":"decorator","cell":"I-9/a4","box":[1086,1198,1122,1234],"ids":["arch-north","arch-east","arch-west","arch-south"],"severity":"low","category":"readability","title":"The arches look like closed huts",
 "text":"The square of each arch is a full dark outline, so it reads as a small building with four shut walls. In 3D it is a base about half a yalm high with a pier at each corner and open sides; people can walk in between the piers. Right: the edge of the base in the lighter rm-s-decoration, as the circle in it has, with the four slanted wings kept dark and a short dark corner at each pier. All four alike. Also in: F-5, K-6, C-8, H-9, I-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 38/105, Apollyon

The map is right in its ways and rims. Three findings, all low, all for the decorator.

## Routes

The four fields are islands with no exit, so each walk goes from tongue to tongue inside one field.

- North field: north-west tongue (F-4) by the arch (F-5) and the trees (G-5, H-5) to the north-east tongue (H-4), the south-west tongue (F-6) and through the neck (H-6) to the south-east tongue (I-7). All open, all ends closed.
- East field: north-west tongue (J-5) by the arch (K-6) and the bones to the north-east tongue (M-6) and south to the south-west tongue (L-8). All open.
- West field: north-east tongue (E-7) by the arch (C-8), the mound (D-9) and the skeleton (E-10) to the south-west tongue (D-12). Open; raised the rock pair in D-10.
- South field: north-west tongue (H-9) by the arch (I-9) to the north-east tongue (K-9), the south-west tongue (G-12) and by the skeleton (I-11) to the south-east tongue (J-12). Open; raised the two trees in J-11.
- All four arches read as closed huts: raised once.

## Checks

- reach: the four islands are meant (the cartographer's handoffs); the ground between them is empty air in the height map and in 3D.
- drops: the 65 places are bones, rocks and the arches' bases. None needs a ledge.
- stops: 192 unseen walls, all along the rims. None crosses a way.
- lint, doors, labels, leaders, decor-check: nothing.
- decorator:wood-round-the-arena: no wood stands round the fields, so none is missing.

## Unsure

- For the editors: nothing on the map says how people get from field to field, or in and out. The data here does not say it either (handoff fields-joined). If they are carried, E-13 may ask for red dashed lines.
- The skeleton on the east field has no skull in the data and lies in loose pieces. It is true to the height map but harder to recognise than the other two. Not raised.
- 37 of 77 trees are drawn. Apart from the south leg, each group is there.
- There is no game map, so which scenery matters is a guess.
""")
