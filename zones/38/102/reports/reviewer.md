# Review r0 of 38/102 (Apollyon)

All 50 cells looked at. One finding, low, for `data`. There is no game map, so the map was compared with the texture map, the height map and 3D views.

## Routes

- West ruin (Al'Taieu) to the south-west arm: F-9, E-10, D-11, D-12. Open all the way; the arm ends in a closed rim, where the ground ends and no exit lies.
- West ruin to the lone wall: F-9, F-8, F-7, F-6, F-5. Open; the wall is walked round on both sides, the single pillar beside it is a post.
- Lone wall to the east ruin: F-6, G-5, H-5, H-6, I-6. Open; the ruin is entered from every side between its four walls, over two low steps.
- East ruin to the south-east arm: J-6, J-7, K-7, K-8, L-8. Open; the arm ends in a closed rim, where the ground ends and no exit lies.

## What the tools flag, and why it is fine

- lint, 6 loose ends: the lone wall and the four broken walls of the east ruin end in the open in the height map too.
- drops, 8: seven are the pillar bases of the west ruin, which are posts (W-05); the one at (842, 874) is the clump of scrub-4.
- reach, one island: the rim is closed on purpose (handoff rim-closed). The way out is a spot on the floor, not an opening. I agree.
- labels, no leader on Al'Taieu: it stands about 11 px from the ruin's west pillar.
- stops.geojson: its unseen walls run just inside the rim, none across a way, and it has no drop.

## Unsure

- The spot of the way to Al'Taieu: the table of exits and the marker promyvion_exit are about 165 px apart. Raised for `data`.
- The scrub is low and twiggy with a few thin stems. The tuft is a plain sign for it; a small bush would do as well. Not raised.
