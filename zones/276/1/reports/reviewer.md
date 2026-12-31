# Review r0 of map 276/1, Ra'Kaznar Inner Court (regeneration ticket #1021)

All 106 cells looked at. No new findings, and none was open. The five new remarks are followed.

**The ticket:** done.

- The square at H-7 is one closed line, x 974 to 1118, y 817 to 961, filled brown, with no floor inside. The corridor at I-7 runs on to x 1118 and ends at the shaft's line.
- The name Outer Ra'Kaznar stands south-east of the shaft, with a straight leader from a dot at (1165, 888) and no arrow. The place round (1120, 888) is free for the later sign.
- The platform, corridor and square hall at K-7 to M-7 have paler lines and keep their floor.

**Also new:** Moh Gates, Woh Gates, Sih Gates and Dho Gates have their names, small and pale, beside their chambers. No remark asks for them, but N-02 does.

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
- **A stub at J-7:** the game map draws a short stub under the platform, at about (1236, 916). The floor data has none there, so the closed platform is right by M-03.
- Nothing on the map tells a player that the teleporters inside the zone lead on; signs for warps are not built yet (P-01).
- The square hall's height is not known, so its tone says nothing about it.

## What the checks print

- `doors` flags all four doors: their boxes are wider than the corridors, and the flagged walls are the corridors' sides. The ways are open.
- `reach` flags (595, 782) and (1427, 654): both lie on a rim just outside a wall. The four loose bridge pieces are meant.
- `drops` lists 134 spots with no line. The tallest, 5.7 to 6.6 yalm, are small raised things of 1 to 3 yalm: one at the middle of each of nine small platforms, such as (1236, 888), and others where the halls' pillars stand. They need no line (W-05, W-08). I looked at one in the height map and took the others by their place and size. The rest I read are up to 2.6 yalm, at door frames and in hall corners.
- `stops.geojson` has no drop, and no unseen wall across a way.
- `labels`, `leaders`, `lint` and `decor-check` find nothing.
