import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map, and all ways, exits and passages are open. The two new ledges in the tunnels at L-7 and M-8 are there with their small red arrows, and the five older arrows are half their size and clear of the walls. One fault of compose is left for the editors: a few ragged pale strips on cave floor."
d['remarks']={"cartographer:tunnel-drops-ledges":"followed","decorator:tunnel-drops-arrows":"followed","decorator:smaller-red-arrows":"followed"}
d['changes']=[
{"id":"F003","status":"fixed","why":"Looked at all seven red arrows at zoom 12 to 14: the light border now fades only the piece of ledge under the arrow, as E-09 has it. The tunnel and cave walls keep their full dark brown."},
{"id":"F004","status":"open","why":"Better, but not gone: the large patches are now an even tone, yet ragged pale strips with cut edges are left along the walls at K-8/a2, b2 and d2 and along the east wall of the cave at J-6/d4 and J-7/d1."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 195/16

All 57 drawn cells looked at. The three remarks are followed. Nothing new is raised. F003 (compose) is fixed, F004 (compose) stays open for the editors.

## Remarks

- tunnel-drops-ledges: ledge-13 (L-7) and ledge-14 (M-8) run from wall to wall at the places named.
- tunnel-drops-arrows: one-way-6 points east, one-way-7 west, both at size 0.3 and across their ledge.
- smaller-red-arrows: one-way-1 to one-way-5 have size 0.5, cross their ledge and keep 4.7 px or more from the middle of every wall line. The ledge shows on both sides.

## Routes

- Exit z5f2 (D-4) by C-4, C-5, D-5 to D-7, the end chamber at D-4 and the dead end at E-6: open; a part of its own, as on the game map.
- Exit z5f0 (C-9) by B-9 to A-8 and B-8: open; a part of its own, as on the game map.
- Exit z5fa (F-9) by F-8 to the cave at F-9, G-10 and back over ledge-1: open; the arrow shows the drop.
- Exit z5f4 (G-7) by H-7, I-7 to I-8 and J-7: open; ledge-2 is met from below, so there is no way on.
- Exit z5f6 (N-6) by N-7, M-7 to K-7, L-7 and M-8: open; ledge-3, ledge-13 and ledge-14 are met from below.
- Exit z5f8 (J-8) by J-9, I-10, J-11 to K-12: open; ledge-4 and ledge-5 are met from below. The corridor over the cave bend at J-9 reads as the upper one.
- Middle part, from L-9 and J-10 by K-8 to the drops at J-7, K-7, L-7 and J-10: open, each drop has its arrow.
- East part, from L-10 by M-10, N-10, N-9 to the drop at M-8: open, the drop has its arrow.
- Passage to 195/14 (K-13) by L-13, L-12 to the drop at K-12, and to the curled dead end at L-12: open.
- Passage to 195/17 (L-12): a short dead end of its own, one wall away from the curled way.

## Checks

- lint: 7 loose ends, all the open ends of cave shelves (handoff cave-shelves).
- reach: 7 places, all explained by handoffs; the drops in stops.geojson agree.
- drops: every drop of stops.geojson has a line and an arrow. The rest of the list was not cropped one by one: the many 2.0 yalm entries lie in the chambers, where the handoffs name coffins and platforms.

## Unsure of

- one-way-6 and one-way-7 almost touch the walls: about 1.4 px to the middle of the wall line. The tunnel is 10 px wide and 0.3 is the smallest size, so I accept it.
- The undrawn coffins measure up to 2.0 yalms high in the drops list. The game map leaves them out, so I raised nothing.
- wall-3 (J-9), the short faint line in the exit corridor, is right by F-07, but a player may take it for a stray mark.
""")
