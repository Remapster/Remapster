import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena reads at once: a grass disc in a dark pit with free rock pillars, and steps east into a closed cave. The two side clefts of the west terrace now have their four ledges, as the ticket asks. One small sunken shelf on the disc's southwest rim still lacks its line."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['coverage']['H-9']="southwest rim of the disc and two free pillars, closed; a sunken shelf inside the rim has no ledge (raised)"
d['coverage']['F-8']="terrace with its ledges (ledge-1 to ledge-4) where the heights drop, pale, all joined; a step of 1.1 yalms near x 758 is left plain, borderline under W-05"
d['new']=[{"role":"cartographer","cell":"H-9/b2","box":[1000,1112,1032,1138],"ids":["floor-1","wall-1"],"severity":"low","category":"missing",
"title":"The sunken shelf on the disc's southwest rim has no ledge",
"text":"Inside the drawn rim lies a grass shelf of about 20 by 18 px that looks like part of the flat disc. heightmap.arena has it at -3.6 to -3.8 yalms, with the disc beside it at -1.7 to -2.2, so it lies 1.4 to 1.9 yalms lower. The edge is sharp: on its east side the height changes by 1.4 yalms within 2 px. The texture and the 3D view from (1000,1150) show a bare rock face there. W-05 asks for a line, and the shelf is too wide for the exception for low shelves of up to 10 px. Right would be one ledge at full strength, as this is the reached floor, from wall-1 at about (1001,1115) by (1014,1114), (1026,1115) and (1028,1124) to wall-1 at about (1030,1136), with the floor kept on both sides. It is small and leads nowhere, so nobody goes wrong by it."}]
d['changes']=[{"id":"F001","status":"fixed","why":"All four ledges are drawn, pale, and end on wall-10. I checked them against a height grid of 4 px: ledge-9 lies on the step from 11.5 to 8.1 yalms, ledge-10 on 8.1 to 4.1, ledge-11 on 8.1 to 4.9 and ledge-12 on 5.2 to about 8."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 31/101, Monarch Linn (regeneration ticket of 2026-12-31)

The map is sound, and the ticket is done: both side clefts of the west terrace have their ledges, on the height steps of the data. F001 is fixed. One new finding, `low`: a small sunken shelf on the disc's southwest rim has no line (H-9). The review of the last run missed it.

## Routes

- Disc to the closed chamber: I-8, J-8, K-8, L-8, M-8. The steps read as the only way off the disc, and the cave ends in a wall. The data has no exit there. Nothing raised.
- Round the rim of the disc: H-8, H-7, I-7, J-7, J-8, J-9, I-9, H-9. The rim is closed all round and the brown reads as a drop. In H-9 a shelf inside the rim lies 1.4 to 1.9 yalms lower and looks flat: raised. At I-9 the disc touches the south cliff: the real gap is 5 to 8 px wide and the rock beyond lies lower, so one line is right.
- West terrace, from the pit to its west end: G-8, F-8, E-8, D-8, with the lower corner in E-9. Pale throughout; its ledges are where the heights drop.
- Side clefts of the terrace: F-7, F-6 and F-9. Each now shows two drops (ledge-9 to ledge-12). Cleared up.
- North cave: I-6, I-5, I-4. Its mouth is a drop to the pit and its end is closed, with no exit in the data. Nothing raised.

## Checks

- lint, reach, doors, labels, leaders and decor-check: nothing to raise. The parts that reach lists as cut off all have a handoff, and I agree with the reasons.
- drops: 55 beside walked floor. I did not go through each. Instead I compared the heights of heightmap.arena every 2 px inside the three drawn floors, for steps of 0.9 yalm or more over 6 px from a line (`scratch/steps.py`). I followed up the larger groups: the shelf in H-9 is raised; the foot of the wall at the chamber's entrance (L-8) is a shelf of 1.2 to 1.7 yalms under 10 px wide, which W-05 leaves without a line; the rest I measured are stones, or wall feet beside a line. I did not measure the small groups of a few px one by one.
- Nothing of the last map is gone (`gone.md`).
- `stops.geojson` is empty, and there is no game map: neither could confirm anything.

## Unsure

- Whether people who step down onto the shelf in H-9 can get back up. If not, W-05's line would want a red arrow too (E-09). The data records no drop there; only a try in the game tells. I asked for the line alone.
- A step of about 1.1 yalms on the terrace (F-8, near x 758, y 982 to 1017) has no line. It is some 35 px long, not 15 as the last report said. The texture shows no edge there, nobody is known to reach it, and it is borderline under W-05, so I did not raise it.
- Whether the pit can be fallen into, or an unseen wall holds people on the disc. It is drawn as a pit either way.
- Whether players ever stand on the west terrace. If so, its lines need full strength.
- The upper cave (16 yalms) over the lower one is left out, though the brief asks for a bar. I agree, as it would hide floor people walk on and nobody was found to reach it. An editor may want it otherwise.
- The conifer on the terrace is left out under T-06. I agree.
""")
