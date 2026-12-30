import json
tower="Horutoto tower drawing on its true place as on the original, no ring, room, exit name or arrow; nobody can go in. "
cov={
"S1":tower+"Its top covers the field's wall behind it, as on the original.",
"S2":"New way to Fort Karugo-Narugo [S]: open dashed covered way, gate and open cutting fit heights and texture; arrow in line with the way. The mouth at (1095, 602) looks narrow, but follows the floor.",
"S3":"Closed at the Yagudo gate, x 1328, nothing drawn behind; the small tower circle is clear of the wall.",
"S4":"Yagudo tower circle beside the road is fine; row 11 stands on rock out of reach, row 18 is a tree. Ledge fits the heights.",
"S5":"Stone tower closed and at its place, outpost and its name gone. Craters and short barricades rightly left out (W-08), the road runs on.",
"S6":"Only craters and short barricades differ, walked through or past, not on the game map; right to leave out.",
"S7":"Way to Giddeus closed at y 925, nothing drawn behind; tower circle clear.",
"S8":"One crater place, nothing to draw; wall as the original.",
"S9":"Craters only, row 31 shows nothing to draw; road and walls clean.",
"S10":tower+"Craters left out rightly. Way to Windurst Waters [S] open; its brown arrow stands 8 px east of the tunnel's end, raised.",
"S11":"Closed at the Yagudo gate, x 1404, tower circle clear; craters in J-7 rightly left out.",
"S12":"The way behind the closed gate is gone, bare paper (E-11).",
"S13":"Tunnel mouth closed by ledge-101 from wall to wall at x 860, no red arrow, both as the remarks ask; west end closed. The reach island is meant.",
"S14":"Way to Port Windurst closed after the short nook people can walk; craters left out rightly; road and big gate as the original.",
"S15":"Banner words at full size on bare paper, clear of the grid lines.",
"S16":"Bare paper beside the crest, clean.",
"S17":"Banner words clean, between grid lines.",
"S18":"Crest whole and clean.",
"S19":"End of the banner words, inside the frame.",
"S20":"Right side of the crest, inside the frame, clean.",
"S21":tower+"Hill south of it and the shore as the original.",
"S22":"Craters only, rightly left out; road, hills and walls as the original.",
"whole":"Same land, water, roads, hills and names as the original but for the closed ways, the fort way, the outpost and the banner size. No other difference found in game map, texture or floor. Both exit names are nearest to their arrows."}
t="followed"
rem={k:t for k in json.load(open('round.json'))['new_remarks']}
new=[{"role":"decorator","cell":"J-9/c3","box":[1264,1116,1290,1214],"ids":["exit.zone_line:z2n0"],"severity":"low","category":"correctness",
"title":"The arrow to Windurst Waters [S] stands beside the end of its tunnel",
"text":"The drawn way ends at about (1272, 1128), but the arrow of exit.zone_line:z2n0 starts at x 1280, 8 px east of it. E-05 has the arrow start where the drawn road ends, and on the original it stands at x 1272, in line with the tunnel. Right: the arrow at x 1272, the name staying clear below it."}]
json.dump({"format":"remapster-review-delta/1","summary":"The map matches its original wherever the game does and shows each real change. The new remarks are followed: the tunnel in G-9 is closed by a ledge without an arrow, the three towers are only the tower drawing, the banner has its full size, and the four red arrows stand at real drops. One low finding: the arrow to Windurst Waters [S] is 8 px off its tunnel.",
"remarks":rem,"coverage":cov,"new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 95/0, West Sarutabaruta [S]

One low finding: the arrow to Windurst Waters [S] stands 8 px east of its tunnel's end. All 22 spots and the whole map were looked at. Reach, doors, labels, leaders, lint and decor-check are clean, but for what the original has too and the tunnel at G-9, whose closing is meant.

## The four red arrows (remark one-way-arrows-from-115)

At each, the height map shows a sharp edge, `stops.geojson` has a drop, and the floor on both sides is reached. All four stay.

| arrow | drop there, yalms | toward |
|---|---|---|
| one-way.west-valley (F-5) | 8.3 | south |
| one-way.west-terrace (H-7) | 7.0 | east |
| one-way.starfall-ledge (I-7) | 6.3 | south |
| one-way.south-pass (G-9) | 7.3 | south |

The data has a way back up elsewhere for each, but not at the ledge.

## Routes

- Fort Karugo-Narugo [S] to Windurst Waters [S], by I-4, I-5, H-6, H-7, H-8, I-8, J-8: open and clear; raised the arrow at J-9.
- Field to the closed way at F-7, by H-6, G-6, F-6: ends at a wall, the Yagudo tower helps to explain it.
- Field to the closed ways at J-4 and K-7: both end at a straight wall with a tower beside it.
- F-6 to the Northwest tower, by F-5, G-5, F-4: the ledge and its arrow read well.
- H-8 to the Southwest tower and the nook at I-10, by I-9, H-10, H-11, G-11: clear.
- G-8 to G-9 over the ledge: arrow clear; the tunnel at G-9 reads as shut.

## What I am unsure of

- **Tunnel at G-9**: nobody is known to get in, so E-11 would leave it out. It stays because the remark balga-tunnel-ledge says so.
- **Mouth of the way to the fort**, about (1095, 602): the first dash lies nearly in line with the field's wall, so the opening looks narrower than it is. It follows the walkable floor, so I left it.
- **Craters and low barricades** are not drawn: small, walked through or past, and not on the game map (W-08). Showing the battlefield would be a new wish.
- **Banner**: it stands where the remark names, at full size. The decorator says a place nearer to the gate lies partly outside that area.
- **Drops**: the tool lists 22 without a line that the original lacks. The tallest, 5.7 yalms, is at the fort gate, whose towers are drawn. The others are 2.3 yalms or less; I did not go through them one by one.
""")
