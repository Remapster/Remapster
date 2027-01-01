import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='bare-earth':
        e['text']="At four places on the rim the paving and parapet have broken away to bare earth: about (915, 740), (1390, 1075), (1280, 1101) and (1055, 1190). They are floor-2 to floor-5, in the natural floor colour, with a natural rim line and no line towards the paving. People walk on them: they are no holes. Three smaller or inner patches, about (940, 1080), (1092, 1125) and (1152, 1310), keep the laid colour on purpose: with no rim beside them, the natural colour there is flat and the same as the land and the opening at H-8, so they looked like gaps in the floor. Real trees and bushes grow on most of the patches."
h.append({"id":"height-tone","for":["decorator","reviewer"],"text":"The heights of the floor colours are set by hand: lowest -120, main floor -30, highest 0 yalm. The tool keeps at least 120 yalms from lowest to highest, so closer points are not possible. So G-6 is a shade lighter than I-7, and K-6 lighter still; I-7, G-8, J-8, I-9 and J-10 share the plain tone, and G-10 is darker."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F002","reply":"fixed","text":"The four patches on the rim (G-6, H-9, J-9 and K-8 to K-9) are now rm-f-floor_field, floor-2 to floor-5. floor-1 is cut back to their edge, with no line between. In my preview, which has no decorations, they read as earth, because the ground darkens along the rim. The inner patches at (940, 1080) and (1092, 1125), which you did not list, I tried and left laid: away from the rim the colour is flat and the same as the land and the opening at H-8, and they looked like gaps.","changed":["floor-1","floor-2","floor-3","floor-4","floor-5"]},
{"id":"F003","reply":"partly","text":"mg tone does not allow -60, -30, 0: it keeps at least 120 yalms from lowest to highest and fell back to -90, -30, 30. Closer steps are possible on one side of the main floor only. I set -120, -30, 0: G-6 is now a shade lighter than I-7, with the change on the ramp between them, and K-6 is lighter still. I-7, G-8, J-8, I-9 and J-10 still share the plain tone. The other choice, -60, -30, 60, sets off J-10 instead of G-6 and makes G-10 much darker; I took the one that keeps the floor lighter.","changed":[]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Walk of Echoes, 182/107: cartographer, r0 of the ticket run

Only the floor colours changed. No wall line was moved.

## Remarks and findings
- **ticket-2026-12-31** and **F002**: it holds, and is carried out on the four patches on the rim: G-6, H-9, J-9 and the largest at K-8 to K-9. They have the natural floor colour (`floor-2` to `floor-5`), and `floor-1` ends at their edge, with no line between. In the preview they read as earth, as the ground darkens along the rim.
- Left as laid floor: the inner patches at (940, 1080) and (1092, 1125). I tried them too. Away from the rim the natural colour is flat and the same as the land outside and the opening at H-8, so they looked like gaps in the floor. The small one at (1152, 1310) I left without a trial.
- **F003**, partly: `mg tone` refuses -60, -30, 0, as it keeps at least 120 yalms from lowest to highest. With -120, -30, 0 the terrace at G-6 is a shade lighter than I-7, and K-6 lighter still. I-7, G-8, J-8, I-9 and J-10 still share one tone.

## Checks
`svgq.py finish`: lint is clean, and reach reports only the island that is meant. It lists six short drops of 1.0 to 1.2 yalms at the corners of the pond; they are the corner braces, left out on purpose as before.

## Left out on purpose, as before
- Lamp and pillar bases, the corner braces of the pond, the rock spikes at F-10 to G-10, everything outside the parapet, and the flat floors far below.

## Unsure
- The preview here has no decorations and no water. Whether the patches still read well with the bushes on them is for the reviewer to see.
- The sister arenas 182/103 and 182/110 are not in this folder, so I did not compare with them.
- The inner patches differ in colour from those on the rim, though the ground is the same.
- What one sees in the eight-sided opening in the game: sky or black.
- The conflux marker at (1260, 1032) lies in deep water (F004, not mine).
""")
