import json
json.dump({"format":"remapster-review-delta/1",
"summary":"All three findings are fixed and nothing new came up. The four maps fit together: passages are open at the same places on both sides, names are spelled alike, and the gardens and the ways out are now drawn alike on every map.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"Each of the two caves has its own arrow from its open end to its own name, Den of Rancor. The arrows part and cross no wall, so the caves no longer read as one way. The name stands twice within 160 px, which the finding allowed."},
{"id":"F002","status":"fixed","why":"The garden is one even laid floor, as on 159/1 and 159/2. The pond, its edge and both ledges are still there, with no gap or seam."},
{"id":"F003","status":"fixed","why":"The sides past all three exits (F-5, I-6, J-3) are solid and fade out, as on 159/2 and 159/3."}]},
open('out/review-delta.json','w'),indent=1)
p='out/report.md'
open(p,'w').write("""# Zone review r1, 159 Temple of Uggalepih

F001, F002 and F003 are fixed. No new findings, none open.

## Unsure, for the editors

- **Western passage from 159/2 to 159/4.** At 159/2 (1089, 1280) the upper corridor from the gallery lies exactly over the lower corridor to the kitchen, about 9 yalms above it and just as wide. They look like one corridor, so nothing on 159/2 shows that a way to 159/4 leaves from the gallery there. The style guide has no answer for two ways that cover each other exactly.
- **Two names for two exits close together.** On 159/2 Den of Rancor now stands twice within 160 px, against E-05, because a label holds one arrow only. Two arrows to one name would need a change to the label format.
- **Moss in the gardens.** All three gardens are plain laid floor now. If the editors want the moss shown, all three should change.
- **Garden ledges.** 159/3 has a dark ledge where the terrace ends at the pond; 159/1 and 159/2 have only the thin pond edge there. I did not measure the drops, and raised nothing.
- **Length of the ways out.** 159/3 draws its ways out much farther than 159/1 and 159/2. E-02 allows both.

I judged from the maps, textures and height maps, not in 3D.
""")
