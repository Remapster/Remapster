import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='rocks-filled':
        e['id']='rocks-bare-paper'
        e['text']="The four low rocks have bare paper inside (free-rocks-bare-paper, W-08). decor.svg holds no fill for them on purpose: the cartographer cut the floor out along their lines, so the paper shows right up to the outline, as in the two pillars (876, 921) and (1127, 980). If the floor is ever drawn on inside a rock again, it needs a paper fill."
    if e['id']=='exit-arrows-at-way-ends':
        e['text']=e['text'].replace('now starts','starts').replace(', no longer past the zone marker','')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"The four rock fills are taken out. The cartographer has cut the floor out inside the four outlines, so bare paper shows there, as free-rocks-bare-paper asks (W-08). With no fill there is no edge that can part from the line: at zoom 10 the paper meets the inner side of the line all round in all four rocks, and the lines are whole.","changed":["rock-north","rock-middle","rock-south-west","rock-south-east"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report: Yughott Grotto, map 142/2, round r0

A regeneration run, for the solid sides of the ways past the exits (E-02) and new feedback.

- **free-rocks-bare-paper:** done. The four free rocks, (1040, 743), (1129, 930), (1043, 1002) and (1238, 1044), show the bare paper colour; their outlines stay. The grey-brown fills are taken out of `decor.svg`. No paper fill replaces them, because the cartographer has cut the floor out there and the paper shows by itself.
- **F002:** fixed by the same change. Without a fill there is no sliver beside the line.
- **Sides of the ways past the exits:** these are the cartographer's and compose's. In the preview they are solid and fade out at all three exits. Nothing of the decorator's had to change for it.
- **Burrows taken out by the cartographer:** nothing of the decorator's stood in them.
- **Exit names and arrows:** unchanged; they still fit the ends of the ways.
- **Water, landmarks, stairs, names inside the caves:** none. The game map shows none.

`decor.svg` now holds no shapes. The label, leader and decor checks are clean.

## Unsure

- In Remapster the zone markers may cover the tail of the exit arrows. The style guide says where an arrow starts and does not mention markers.
""")
