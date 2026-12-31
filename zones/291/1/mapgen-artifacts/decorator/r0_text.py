import json
p='out/handoff.json'; H=json.load(open(p))
for h in H:
    if h['id']=='torii-place':
        h['id']='gates'
        h['applies_to']={'box':[1364,980,1420,1210]}
        h['text']="The gate of the game map is the stencil gate-reisenjima, 45 px wide, on the way below the open end of the cleft, with the exit's arrow below it (remark gate-on-the-way). It stands outside the floor on purpose. Three small ones, 14 px wide, stand for the ten gates over the path (remark gates-over-the-steps); the thin lines are gone. The two pillars at (1387, 1062) and (1397, 1062) stay, with the way between them open."
    if h['id']=='exit-sanctorium':
        h['applies_to']={'box':[1380,1100,1830,1210]}
        h['text']+=" The arrow starts 47 px below the cleft on purpose, below the gate (remark gate-on-the-way)."
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 291/1 (Reisenjima), round r0 of the regeneration of 2026-12-31

No open findings.

## Remarks
- **gate-on-the-way**, done: the thin gate west of the cleft is gone. The stencil gate-reisenjima, 45 by 39 px, stands below the open end of the cleft, its feet at (1392, 1152), and touches neither line of it. The exit's arrow starts below the gate (gap 47, same length and direction). Name, pillars, steps and boulders are unchanged.
- **gates-over-the-steps**, done: all ten thin lines are gone. Three small gates, 14 by 12 px and all alike, stand with their feet at (1391, 1003), (1391, 1020) and (1391, 1039). They are clear of both walls, and the light track shows between the legs.
- **sanctorium-exit**, still followed: the name stays where it was. Its part about the gate is replaced by gate-on-the-way.
- **bamboo-between-paths**, still followed: nothing changed there.

## Looked at, no change needed
The cartographer's new heavy river banks (remark closed-banks) and the new corner of the rock at the shrine: water, footpath and bamboos still fit them in the preview.

## Unsure of
- The tip of the exit's arrow comes to about y 1204 in the preview, not 1196: compose adds the head beyond the length of 40, as it did before.
- In the narrow ways the footpath fills nearly the whole width and touches the wall lines.
- The exit's place is set by hand in the brief and not exact.
- A small drop into the river at E-10, near (715, 1235), has no arrow, as there is no room for one.
- The small dome at (1054, 807) is on the game map only, and the look of the domes is my reading of L-01.
""")
