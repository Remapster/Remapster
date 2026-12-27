import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows every way, hall, chamber and door of the data, and all the game map draws. Both exits are reached and all 12 doors are open. Two small blemishes are left, both for compose."
d['coverage']['I-8']="walled garden: lawn, paving and pond match the texture; the trunks are roots hanging from the ceiling, so no trees is right; the drops listed are the pond's bed; the free ends of ledge-1 and ledge-2 are cut square"
d['coverage']['K-7']="the broken edge is sheer in 3D, so the one-way arrow east to west is plausible; its light border washes out the ledge"
d['new']=[
{"role":"compose","cell":"K-7/b3","box":[1380,883,1390,909],"ids":["ledge-t5d4bd","one-way.broken-edge"],"severity":"low","category":"readability","title":"The arrow's light border washes out the ledge","text":"The soft border of the one-way arrow lies over ledge-t5d4bd, so the middle of the ledge turns pale grey and only its two ends are dark. L-06 lets a halo take away fills, but no line. Right: the ledge keeps its full ink up to the red of the arrow."},
{"role":"compose","cell":"I-8/b2","box":[1120,988,1184,1006],"ids":["ledge-1","ledge-2"],"severity":"low","category":"design","title":"Free ends of the two garden ledges are cut square","text":"The north ends of ledge-1 (1127,992) and ledge-2 (1177,992) stop in the open at full width. W-10 asks for a point there. The place is right: the ground slopes together at that spot. Right: both lines thin out to a point at their north ends and keep full width at the garden wall."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 159/3

All 22 cells looked at. No finding for the surveyor, cartographer or decorator; two low ones for compose.

## Unsure of

- **One-way arrow at the broken edge (K-7)**: the face is sheer and about 2 yalm high in the height map and in 3D. Whether people can climb it by the rubble was not tried in the game.
- **Door _mfa (J-9)**: it may be a hidden or one-way door. It is drawn as a plain opening, as R-07 asks.
- **Height tone**: the way in lies at 16 yalm, the west hall at 8 and the east at 0, yet the floor looks nearly one tone. This follows from compose's smallest range (120 yalm), so it is no finding.
- **East half**: the game map does not show it, so it could only be checked against the data.
""")
