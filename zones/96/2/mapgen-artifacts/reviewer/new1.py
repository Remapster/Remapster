import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All three findings of the last review are fixed: the platforms are laid floor, the court runs up to the tower doors, and the terrace corners nobody can reach step back. Every way is open and all landmarks and names stand where the game map has them. One blemish came with the lighter platforms: square back corners where the paving is cut off slantwise."
d['changes']=[
{"id":"F001","status":"fixed","why":"All 13 platforms are laid floor and lighter than the earth terraces, as the texture has them. The shape of the back corners is a finding of its own."},
{"id":"F002","status":"fixed","why":"At all five towers the court's floor runs through the gap up to the tower and into the corners inside the curved wall; the pale strip is gone."},
{"id":"F003","status":"fixed","why":"The four outer walls are paler from the vault to the tower and meet both; the ledges to the court keep their strength."}]
d['new']=[{"role":"cartographer","cell":"I-9/d4","box":[1202,1202,1222,1224],
"ids":["floor-19","floor-26","floor-31","floor-37"],
"severity":"low","category":"correctness","title":"Four laid corner platforms have a square back corner that the paving does not have",
"text":"Now that the platforms are lighter, their back corners show as sharp pale squares, in part outside the dashed covered edge. In the upper texture the paving is cut off slantwise there and the earth of the terrace begins. Replace the corner point by two points, about: floor-31 the corner 1204,1204 by 1204,1220 and 1218,1204 (the box); floor-26 the corner 1204,844 by 1204,828 and 1218,844; floor-19 the corner 820,716 by 820,702 and 834,716; floor-37 the corner 820,1332 by 820,1346 and 834,1332. The terrace's natural floor lies below and fills the rest. The dashed lines are the walls under the platform and stay. Also in: J-9, I-10, I-7, J-7, F-6, G-6, F-10, G-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of map 96/2, Fort Karugo-Narugo [S]

F001, F002 and F003 are fixed. One new finding, low, for the cartographer: four laid corner platforms have a square back corner where the paving is cut off slantwise. Nothing of medium or worse is open.

All 56 cells were looked at again. What the checks flag is the same as in r0, for the same reasons: ramp edges that end open at the foot, doors in open mouths or under a terrace, drops inside the gold towers and under the ramps, and the leader of The Spiritwell, which runs as on the game map.

## Unsure

- The laid platforms are now the lightest shapes on the map. That follows from F-01 and their height, but the game map does not set them off. If the editors find them too strong, that is for them to say.
- The two chambers in the east: dashed lines alone do not show that the tunnels at 76 yalms and the chambers at 68 do not join. The style guide has no sign for it, so it is no finding.
- Whether F-03 is meant for pieces as small as the four terrace corners.
""")
