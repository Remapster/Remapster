# Review r0 of map 276/1, Ra'Kaznar Inner Court (regeneration ticket #2031)

All 106 cells looked at. No new findings, and none was open. The one new remark, teleport-names-follow, is followed.

**The ticket:** done.

- Woh Gates: its anchor is at (468, 952), the middle of the chamber at D-7. The name stands west of it, 13 px from the wall.
- Sih Gates: its anchor is at (1684, 760), the middle of the chamber at M-6. The name stands east of it, 5 px from the wall; the rule asks for 3.
- Both names kept their offsets, so they stand 18 and 11 px above the middle of their chambers. Moh Gates and Dho Gates stand 6 and 7 px above theirs. It is clear which chamber each name belongs to, so I raised nothing.

The brown shaft, the name Outer Ra'Kaznar without an arrow, and the paler lines of the east hall are as the earlier remarks want them.

## Routes

- Outer Ra'Kaznar (I-7, the corridor's end at the brown shaft) to Sih Gates (M-6): J-7, J-6, K-6, K-5, L-5, M-5. Clear; door _7o8 is open.
- From L-5 north to the end chamber at M-2: L-4, L-3, M-3, and the side way to the teleporter at M-4. Clear.
- Moh Gates (G-2) to the teleporter at D-3: F-2, F-3, E-3, D-3, and on to the end chamber at C-2. Clear; door _7o9 is open.
- From F-3 east to the teleporter at K-4: G-3, H-3, I-3, J-3, J-2, K-2, K-3, with the side way to the chamber at H-5. Clear.
- Woh Gates (D-7, name in C-7) to the teleporter at C-6: D-8, E-8, E-7, E-6, E-5, D-5, C-5. Clear; door _7oa is open.
- From D-8 south to the teleporters at C-9 and E-11 and the end chamber at C-12: D-9, D-10, D-11. Clear.
- From E-8 east to Dho Gates (I-12, name in H-12): F-8, F-9, G-9, G-8, H-8, H-9, H-10, I-10, J-10, J-11, J-12. The broken stubs at H-8 and I-11 are closed and the hanging pieces pale, so nobody takes them for a way. Door _7ob is open.
- From H-10 west to the teleporter at F-10: G-10, G-11, F-11, E-11, E-10. Clear.
- From J-11 east to the teleporter at L-10 and the end chamber at M-12: K-11, L-11, M-11, L-12. Clear.
- Teleporter at K-8 to the one at K-9: L-8, L-9, with dead ends at M-9 and L-10. Reached only by teleporter, as on the game map.
- East platform (K-7) to the square hall (L-7). Open to each other; no way leads there, and the paler lines say so.

## What I am unsure of

- **The four Gates names** rest on the brief's list, set by hand, which says "Teleport to" and "people only leave here". If they are places of arrival, N-02 gives them no name. I did not check this in 3D.
- **A stub at J-7:** the game map draws a short stub under the platform, at about (1236, 916). An earlier review found no floor there in the data, so the closed platform is right by M-03. I did not measure it again.
- Nothing on the map tells a player that the teleporters inside the zone lead on; signs for warps are not built yet.
- The square hall's height is not known, so its tone says nothing about it.

## What the checks print

- `doors` flags all four doors: their boxes are wider than the corridors, and the flagged walls are the corridors' sides. The ways are open.
- `reach` flags (595, 782) and (1427, 654): both lie just outside a wall. The four loose bridge pieces are meant.
- `drops` lists 134 spots with no line. The tallest, 5.7 to 6.6 yalm, match pillar tops in the brief's table "Not floor", so they need no line. The others I read are up to 2.6 yalm, at door frames and in hall corners. I did not read the last 94, of 1.3 yalm or less.
- `stops.geojson` has 34 short unseen walls and no drop. By their places they lie at the walls and points of halls and platforms; I saw none across a way.
- `labels`, `leaders`, `lint` and `decor-check` find nothing.
