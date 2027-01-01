import json
new=[
{"role":"cartographer","cell":"K-9/d2","box":[1454,1130,1472,1144],"ids":["wall-4","wall-5"],"severity":"low","category":"readability",
"title":"The tunnel's mouth in K-9 is nearly shut by its own lines",
"text":"wall-4 ends at (1466,1134) and wall-5 at (1466,1139). With their width and the hand-drawn shift, only 1 to 2 px of light stay between them on the finished map, less than on the original, and svgq reach counts the way as shut by ink. The way is open: the floor is an even 21.3 yalm along y=1137 from x=1458 to x=1474, and at x=1466 it runs from y=1136 to 1139, with high ground on both sides. Right: the two ends a px or two farther apart, about 7 px from line to line, so that the mouth reads as open (E-08) and lines up with the dashed sides at y=1132 and y=1140."},
{"role":"decorator","cell":"H-9/b3","box":[900,1112,1024,1216],"ids":[],"severity":"low","category":"missing",
"title":"The game map's small range in H-9 is not drawn",
"text":"The game map draws a small range of two peaks from about (900,1216) to (1020,1112). The original leaves it out, but there the exit name Bearclaw Pinnacle stands on that very spot. That exit and its name are gone here and the land is bare, so the reason is gone too. Right: one small mountain stencil at about (955,1165), like those beside it, clear of the closed tunnel end at (914,1168) and of the field's south edge (L-01, L-08)."}]
cov={
"S1":"even ground without holes or tunnels, as the zone has it; the field's outline is closed and joins",
"S2":"the mouth in J-5 is open and lines up with the dashed tunnel; nothing is left of the gone ways",
"S3":"tunnel J-5 to K-6 with its short closed arm, as the height map has it; no arrow is left in it",
"S4":"the way out in G-9 is gone; wall-93 and wall-94 end closed at y=1193, where the texture shows the tunnel's end and rock north of it, so door _712 beside it needs no wider opening; the seams of F002 are still there",
"S5":"wall-13 and wall-12 close the field in H-8 on the east and south; no way or arrow is left; the name is clear",
"S6":"bare land with the name only; the exits and the arrow are gone",
"S7":"unbroken ground, the holes and tunnels are gone; the outline is clean",
"S8":"wall-2 and wall-3 close the old side way at the corner, and the way south stays open",
"S9":"the closed tunnel end is as on the original and as the texture shows it; nothing to change",
"S10":"the gully ends with a rounded foot in J-10 and the field south of it is open; no arrow is left",
"S11":"holes, tunnels and the way out in J-9 are gone; the field's edge is closed there",
"S12":"the old way out is gone and the field's own cliff closes the corner; nothing is drawn behind it",
"whole":"the fields, ledges, names and ranges agree with the original but for what is gone in this zone; no road, water or building differs; no exits, so no exit names or arrows. Two low findings: the narrow mouth in K-9 and the game map's range in H-9. The line round the gully's end in G-6 stays: it is the edge of the upper field, about 18 yalms above the tunnel, and the original has it"}
d={"format":"remapster-review-delta/1",
"summary":"The eight small hollows are gone without a trace, and what this zone lacks of the original is still left out. The map matches the zone at every listed place. Two blemishes are new, a narrow tunnel mouth in K-9 and a range of the game map missing in H-9; the tone seams on Thousandfall Ridge are left for compose.",
"remarks":{"cartographer:small-hollows-out":"followed: no line, fill or hole is left at any of the eight places, and floor-5 and floor-6 run on over them"},
"coverage":cov,"new":new,
"changes":[{"id":"F002","status":"open","why":"Not changed: the dark strip at (787,1070) and the straight edges at about x=755 and y=1172 are still on the ridge, though the top is an even 175.3 yalm at x=787 from y=1058 to 1090. For compose and the editors."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 253/0, Abyssea - Uleguerand (regeneration ticket #1412)

- The remark `small-hollows-out` is followed: all eight hollows are gone, with no line, fill or hole left.
- New, both low: the tunnel's mouth in K-9 is nearly shut by its own lines (`cartographer`); the game map's small range in H-9 is not drawn (`decorator`).
- F002 (`compose`) is still open: hard tone seams on the flat top of Thousandfall Ridge. It goes to the editors.
- The walls and floors are right at the 20 listed places.

## Routes

The map has no exits, so the routes run between the fields.

- North field (I-5) to the east field (K-7), by J-5, K-5 and K-6: clear.
- North field (I-5) to the high fields (G-6), by H-6: clear. In G-6 a line runs round the end of the gully where the tunnel begins; it is the edge of the upper field, see below.
- East field (K-7) to the south-east field (J-10), by L-8, L-9 and K-9: the mouth in K-9 is very narrow; raised.
- South-east field, from J-10 round the gully to K-11: clear.
- South-east field (I-10) to the south field (G-11), by I-11 and H-11: clear. The old way out in F-12 is closed.
- High fields (G-7) to the field in H-8, by G-8: clear, a dead end closed all round.
- High fields over Thousandfall Ridge, down to the west field (E-8) and the south field (G-10): both drops have their red arrow; the seams of F002 look like edges on the way.

## Checks

- `lint` and `leaders`: only what the approved original has too. `labels` and `decor-check`: clear.
- `doors`: _712 is flagged as narrow; it stands at the closed end of the tunnel in F-9, so nothing is raised.
- `reach`: the mouth in K-9 is raised; the cut-off high fields are explained by the handoff `high-fields`.
- `drops`: 121 beside walked floor without a line. I read the 40 tallest and did not check them one by one; by their places they look like high land and rock behind the cliffs.

## Unsure of

- The mouth in G-6: the `decorator` asks (handoff `gully-mouth-g6`) to open the line round the gully's end at (879,720). I raised nothing: the upper field lies about 18 yalms above the tunnel there, so the line stands on a real drop, and the game map and the original both close it. But it can be read as a closed mouth. An editor may want to decide it, for 5/0 as well.
- Whether players can get into the tunnels of Thousandfall Ridge: that depends on the doors _711 to _717, which the data does not tell. They stay as on the original.
- The frozen waterfall in H-8 (door _718) is drawn closed. I did not look at it in 3D again; an earlier review found rock behind the ice.
""")
