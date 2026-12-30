# Review r0 of map 276/1, Ra'Kaznar Inner Court (regeneration ticket #498)

All 102 cells looked at. No new findings. F001 (the missing east hall) and F002 (the touching bridge piece) are fixed, and the three new remarks are followed.

**The ticket:** done. The west way at I-7 is open and fades out into the thin square, with an arrow from its end and the name Outer Ra'Kaznar beside the square.

## For the editors to decide

- **Four teleporters to other zones have no name.** The zone's list of exits has Moh Gates (919, 254), Woh Gates (471, 960), Sih Gates (1689, 771) and Dho Gates (1108, 1535), marked "Teleport to". E-04 speaks of a door, gate or boat, and the ticket does not name these four, so I raised no finding. I looked at the first chamber in one 3D view, eastwards: no door or gate shows. If E-04 is meant for teleporters too, four names are missing.
- **The east platform, corridor and hall have full lines.** The floor data gives no way to them (788 square yalms out of reach, K-7), but the game map has them in its floor colour. By F-03 an editor decides when only one of the two holds. Paler lines would be the other choice.

## Routes

- Outer Ra'Kaznar (I-7) to Sih Gates (M-6): J-7, J-6, K-6, K-5, L-5, M-5. Clear; door _7o8 is open.
- From L-5 north to the end chamber at M-2: L-4, L-3, M-3, and the side way to the teleporter at M-4. Clear.
- Moh Gates (G-2) to the teleporter at D-3: F-2, F-3, E-3, D-3, and on to the end chamber at C-2. Clear; door _7o9 is open.
- From F-3 east to the teleporter at K-4: G-3, H-3, I-3, J-3, J-2, K-2, K-3, with the side way to the chamber at H-5. Clear.
- Woh Gates (D-7) to the teleporter at C-6: D-8, E-8, E-7, E-6, E-5, D-5, C-5. Clear; door _7oa is open.
- From D-8 south to the teleporters at C-9 and E-11 and the end chamber at C-12: D-9, D-10, D-11. Clear.
- From E-8 east to Dho Gates (I-12): F-8, F-9, G-9, G-8, H-8, H-9, H-10, I-10, J-10, J-11, J-12. The broken stubs at H-8 and I-11 are closed and the hanging pieces pale, so nobody takes them for a way. Door _7ob is open.
- From H-10 west to the teleporter at F-10: G-10, G-11, F-11, E-11, E-10. Clear.
- From J-11 east to the teleporter at L-10 and the end chamber at M-12: K-11, L-11, M-11, L-12. Clear.
- Teleporter at K-8 to the one at K-9: L-8, L-9, with dead ends at M-9 and L-10. Reached only by teleporter, as on the game map.
- East platform (K-7) to the square hall (L-7). Open; no drawn way leads there (see above).

## What I am unsure of

- The teleporters come from a list set by hand. Nothing on the map tells a player that these dead ends lead on; signs for warps are not built yet (P-01).
- The square hall's height is not known, so its tone says nothing about it.

## What the checks print

- `doors` flags all four doors: their boxes are wider than the corridors, and the flagged walls are the corridors' sides. The ways are open.
- `reach` flags (595, 782) and (1427, 654): both lie on a rim 1 px outside a wall.
- `drops` lists four spots of at most 2.7 yalm in the corners of the hall at F-3, too small for a ledge, and one at (1125, 1065), a bridge piece that is not on the game map.
- `labels`, `leaders`, `lint` and `decor-check` find nothing.
