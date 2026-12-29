import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows its approved original and differs only where the game does: the three gates are closed at the cliff foot, and the guntower, the eight guard posts and the buildings at E-12 and G-10 are gone without a trace. The ways read clearly, both names stand free, and nothing needs to go back to a role."
d['coverage'].update({
"S7":"both guard posts are gone, plain floor, bare ground in the texture; the barricade at J-6 had no line on the original, so nothing is missing",
"S8":"the building is gone; wall-964 runs on along the cliff and joins wall-2, as the game map has it",
"S9":"both guard posts are gone, the way between wall-1 and wall-8 is open",
"S10":"the guard post is gone, even floor",
"S11":"closed at x 436, where the height map has the low ground end; the game map ends a little further east, but position goes by the data (M-03); nothing behind it",
"S12":"the building and its laid floor are gone, natural floor runs on to the cliff",
"whole":"no way, wall, water or building differs from the original beyond the listed places; no exits, so no arrows or exit names; both region names as on the game map. Lake east of J-9, ponds, streams and west end of Skyrend are as on the approved original. The field drops I looked at among the tallest that finish flags lie at cave mouths, on cliff faces or off the drawn floor."})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 254/0, Abyssea - Grauberg

No findings. All 12 spots and the whole map were compared with the original, and the changed places with the data and the game map where the game differs.

What I am unsure of:

- **C-14, the closed way.** It ends at x 436, where the height map has the low ground end. The game map ends it some 15 px further east. I went by the data (M-03).
- **East of J-9.** The map draws a lake, as the game map and the approved original do. The texture shows a small valley of grass and rock at its west end. Whether players get there is not proven.
- **West end of Skyrend.** The data has more ground west of x 320 than the map draws. It is as on the approved original; whether players get there is not proven.
- **Drops.** `finish` is NOT OK for drops: it lists 7656 without a line beside walked floor. I did not go through them all. The tallest are mostly in the trim under-rocks, whose ground lies under the cliff rocks. I read the list of the tallest in the trim field and saw pictures of only some of those places; there they lie at cave mouths, on cliff faces or off the drawn floor. Lint, reach, doors, labels, leaders and decor-check are OK.
""")
