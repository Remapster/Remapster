import json
f='out/handoff.json'; h=[e for e in json.load(open(f)) if e['id']!='dark-gravel-dry']
h+=[
{"id":"ponds-filled","for":["reviewer"],"box":[738,632,1800,1828],"text":"Eight ponds are filled with rm-f-pond, as the cartographer's handoffs pond-h7, ponds-south, pond-g5, pond-f6, pond-l11, pond-m10 and pond-n14 ask, after remark hollows-with-water and W-12. This replaces what F007 and F008 settled about dry pits. The pictures show bare ground there; the floor data has deep water."},
{"id":"map2-arrow-smaller","for":["reviewer"],"box":[1620,1286,1700,1330],"text":"drop.map2-ledge is now 0.8 of its full size, at the same spot. The new shore ran through the tip of its head. The head now lies in the pond on purpose, as the pond reaches up to the ledge."},
{"id":"floor-short-of-shore-h7","for":["cartographer"],"box":[1030,936,1046,962],"text":"Minor: floor-1 runs by (1036,945) and (1036,947), while the shore wall-41 has (1038,947), so up to 2 px between floor and shore had no floor. The pond's fill covers the strip. Moving those two floor points onto the shore would settle it."},
{"id":"small-water-left-out","for":["reviewer","cartographer"],"box":[388,690,446,782],"text":"No water is drawn at (397,775) in the plank chamber, though the brief lists it as a hollow with water, nor on the small patches of M-13 to N-14. They are floor in the drawing, which would hide water, and the cartographer has open questions on both (plank-chamber-water, small-puddles). If they become ponds, I fill them."}]
for e in h:
    if 'box' in e: e['applies_to']={'box':e.pop('box')}
json.dump(h,open(f,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator report, map 176/1

## This run, round r0

- **Ponds, new**: eight ponds are filled with the pond colour, right up to the cartographer's lines: H-7, two in the south chamber (J-12), G-5, F-6, L-11, M-10 and N-14. The editors' remark hollows-with-water and W-12 ask for them. The first three were brown pits in the last run.
- **central-steps-arrow, done in the last run and kept**: no stair lines in H-8, one red arrow across the northernmost ledge, pointing north.
- **east-steps-arrow, done in the last run and kept**: no stair lines in K-7 and K-8, one red arrow across the southernmost ledge, pointing south. The plank steps in C-6 stay.
- Both arrows are about 41 px long, not 45, so that floor stays free on both sides of the head.
- **Arrow in M-10**: made smaller, 0.8 of full size, as the new shore ran through its tip. Its head lies in the pond, which reaches up to the ledge.
- There were no open findings. The labels are unchanged.

## On the map

- **Water**: the eight ponds.
- **Stairs**: the plank steps into the north-west chamber.
- **Red arrows**: the two tunnels, and the drop beside the ways to map 176/2 (M-10).
- **Labels**: the two exits. "Yuhtunga Jungle" stands near where the game map prints it. "Norg" is not on the game map; its name comes from `exits.json`.
- **Landmarks and other names**: none, as on the game map.

## Left out

- Water at (397, 775) in the plank chamber and on the small patches in M-13 to N-14: the drawing has floor there, and the cartographer has asked the editors about both.
- Hanging roots, fences, skulls, broken boards, the mossy mounds and discs, and the low rock shelves: small scenery that the game map does not draw.
- Arrows at two narrow rock rims beside the wall, near (870, 640) and (795, 832). The data lists short drops of about 1.8 yalm there, but the map draws no ledge.

## Unsure

- **Plank chamber**: the brief lists its water as a pond, but only a strip of it is marked in the data. Whether all the low ground there is water needs a look in the game.
- **Walkway in the south chamber**: it has no arrows, as the data has unseen walls along both edges. They come from a simulated walker, not from a try in the game.
- **Rope ramp**: the crossed ropes at the edge of the plank stage could also be a barrier; I kept to the cartographer's reading.
''')
