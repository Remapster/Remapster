# Review r0 of 201/101, Cloister of Gales

No findings. All 55 cells were looked at. There is no game map for this map, so it was judged by the heights, the texture, the walkable floor and the 3D view.

## Routes

The map has no exit, passage or named place, so the walk starts on the largest floor.

- North ground to the way: J-6, I-7, H-7, G-7, F-7. Open all along; the neck at G-7 is about 60 px wide. Nothing raised.
- The way down and round its two bends: F-7, E-8, D-9, E-10, E-9, F-9, F-10. The two stretches side by side at E-9 read as separate; the ground turns round the end of the open air at F-9 on a gentle slope. Nothing raised.
- The way to the south arena: F-10, G-10, H-11, I-12. Open, with no step and no unseen wall across. Nothing raised.
- North ground to the crater: I-4, J-4, J-5, K-5. Closed by wall-17. Cleared up: the rock face behind it is steeper than 45 degrees in places, rises 2 to 6 yalms, and the walkable floor ends at it.
- The lobes beside the crater: I-3 and L-5. Both are dead ends at the edge of the rock, as in the data.

## Tools

- lint: one stub, wall-12 (25.5 px). It joins its neighbours at both ends, so it is no fault.
- reach: one island, meant (handoff no-way-out). I agree: the one exit in the data stands in the middle of the arena and was set by hand.
- drops, doors, labels, leaders, decor-check: nothing to look at.

## What I am unsure of

- **Two fights on one map?** The data calls the way and the north ground out of reach from the exit that was set by hand. The ground runs on unbroken and no unseen wall crosses it, so full lines look right to me. If players cannot get from one part to the other in the game, an editor decides whether one part gets paler lines (F-03).
- **The two low shelves (F-8, G-9).** Their ledge lines stand on drops of 1.7 to 2 yalms (the handoff says about 1). The last stretch of ledge-t46b83 (G-10) and of ledge-t0d7a8 (F-8) has little or no drop and follows the unseen wall. I left both, as people are stopped there.
- **The air between the two stretches of the way (E-9, F-9).** wall-td32b9 is one line for 5 to 7 px of air. At its east end, near (690, 1106), the real gap is already 10 to 16 px, so the lines lie up to about 9 px off there. That is under a yalm, and I did not raise it.
- **Height.** The south arena lies about 14 yalms below the north ground, and the tone hardly shows it. That comes from the usual settings (`mg tone`); an editor may want more.
- **The floating rocks and the rock rings over the crater** are left out, as T-06 asks. Without a game map nobody can say whether the game would draw them.
