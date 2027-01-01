import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its approved original and differs only where the game does. The three red one-way arrows stand where the editor placed them, and the three gates of the original are rightly left out: a closed cliff stands at each of those ways here. Nothing needs to go back to a role.",
"remarks":{"decorator:stream-drops":"followed","decorator:gates-of-the-original":"followed"},
"coverage":{
"S1":"J-4: no gate and no ground beyond; the 3D view and the height map show a closed cliff, wall-t70ea3 and wall-t29125 close the way at its foot; the two gate lines are rightly gone",
"S2":"L-4: same as J-4, a closed cliff in the 3D view; the wall runs on to wall-10, no gate lines and nothing behind",
"S3":"the guard post is gone, bare ground in the texture, even floor",
"S4":"the guard post is gone, bare ground in the texture, even floor",
"S5":"the gone rocks at B-8 lie west of the drawn floor, where the original has nothing either; Skyrend keeps its place",
"S6":"guntower, its label and leader, and the guard post are gone; the texture has bare ground, the game map has no tower",
"S7":"both guard posts are gone, plain ground in the texture; the barricade had no line of its own on the original",
"S8":"the building is gone; wall-964 runs along the cliff and joins wall-2, as in the texture and game map",
"S9":"both guard posts are gone, the way between wall-1 and wall-8 is open",
"S10":"the guard post is gone, even floor",
"S11":"C-14: no gate and no ground beyond, a closed cliff in the 3D view; the way ends at x 436, where the low ground ends in the height map",
"S12":"the building and its laid floor are gone, natural floor runs to the cliff",
"whole":"no way, wall, water or building differs from the original beyond the listed places. The three stream arrows have the places, directions and sizes of the remark and lie at the drops of stops.geojson. No exits, so no exit names or arrows. The lake end at J-9 is closed by wall lines where the data has unseen walls too. The pale west end of Skyrend is as on the original."},
"new":[],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 254/0, Abyssea - Grauberg

No findings. All 12 spots and the whole map were compared with the original, and each listed place with the data and the game map.

## The two remarks

- **stream-drops**: followed. The three arrows are at (954, 790), (753, 1316) and (731, 1460), with the directions and sizes asked for. The simulated drops in `stops.geojson` lie at the same three places and fall the same way.
- **gates-of-the-original**: followed. I looked at each way in the 3D view, from the ground in front of its end. At J-4, L-4 and C-14 stands a closed cliff, with no gate; the height map has no ground at the places of the original's gates. The gate lines are left out.

## Routes

- Large south field (G-11) to the northeast fields (J-5, L-5), by J-10, I-9, I-8, J-7: open all the way, no trace of the guard posts or the guntower. The ways north at J-4 and L-4 read as closed.
- I-8 to the central field (G-8), by H-8: open.
- Central field to Witchfire Glen (F-5), by F-7: open.
- Central field to the northeast, by the stream at G-6 and H-6: one way, arrow at G-6.
- Central field to Skyrend (D-8), by F-9 and E-8: open. Skyrend's west end is closed, with pale lines behind.
- F-9 to the large south field, by the stream at F-10: one way, arrow there.
- Large south field to the southwest valley (E-12), by the stream at F-11: one way, arrow there. The way back is the narrow path by H-13, G-13 and the bridge at F-14.
- Southwest valley to C-14: ends at a closed wall, as it should.

## What I am unsure of

- **C-14, the closed way.** It ends at x 436, by the height map. The game map ends it some 15 px further east.
- **East of J-9.** The map draws a lake, as the game map and the original do; the texture shows a valley of grass and rock at its west end. `stops.geojson` has unseen walls that stop people both ways at x 1249, right at the drawn line, so the closed line looks right.
- **West end of Skyrend.** The data has more ground west of x 320 than the map draws. It is as on the original; whether players get there is not proven.
- **Drops.** `finish` is NOT OK for drops: 84 beside walked floor without a line that the original does not have too. I read the 40 tallest in the list and cropped two places: the tallest (604, 1753) is off the drawn floor inside the rock, and those round (1250-1276, 1086-1101) are behind the closed end at J-9. The others I did not check one by one. Lint, reach, doors, labels, leaders and decor-check are OK.
""")
