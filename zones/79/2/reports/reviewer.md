# Review r0 of map 79/2, Caedarva Mire (regeneration ticket #1364)

All 108 cells were looked at. Nothing new is raised. Two findings are fixed, two low ones stay open. No role has to run again for a medium or worse.

## What changed since the last review

- **The signs of Arrapago Reef**: 3 (z27g), 5 (z27e), 9 (z27a) and 5 (z27c) each stand across the end of their way and open toward it. F014 is fixed.
- **The numbers**: each stands above or beside its own bracket. The two 5s no longer stand together, so F017 is fixed.
- drawing.svg and decor.svg are the same as at the last review. labels.json is another file than then; its old version is not in this folder.

## Open

- **F005** (compose; O-1, O-13): the coasts wall-2 and wall-7 fade away with the sea.
- **F016** (decorator; F-8): the top leaf of bush-23 touches the coast at 818,1046.

## Routes

- z27g (3) to z27e (5): G-6, F-6, F-7, G-7, G-8. Tunnel, two one-way drops, tunnel. Clear; both signs close their way. stops.geojson has a drop at both arrows, with no way back.
- z27a (9) to z27s (Map #7): H-8, G-8, G-9, G-10. Over the drop at one-way-3, then south between the two springs to the tunnel. Clear.
- z27a to z27q (Map #12): H-8, H-9, H-10, I-10. Tunnel, east basin, tunnel. Clear.
- z27c (5) to the west basin and G-10: G-9, F-9, G-10. Clear.
- G-10 to H-10 by the short tunnel: clear, both mouths open.
- H-10 to the camp: I-10, I-9. The narrow way north is open to the tent; the name and leader say where the portal leads. The tunnel west of it fades out without a name (handoff periqia-door).
- The other islands have no way in the data and none on the map. Their coasts follow the game map.

## What I am unsure of

- **What the ticket's change is**: it names only map.svg, and the folder has no changed.svg and no older map.svg. I see new places for the signs and their numbers; I cannot rule out that something smaller was changed and got lost. gone.md says that nothing is gone.
- **The portal's name** is written by hand. If mapgen adds one of its own, the name would stand twice (handoff portal-name).
- **5 for both z27c and z27e**: nothing in this folder shows whether both lead to map 5 of Arrapago Reef.
- **The drops in F-6 and F-7**: heights and the simulated walker agree that people get down and not back up. No test in the game is known to me.
- **The ground south of the basin in G-10** is left out; the simulated walker calls it out of reach.
- **Coasts under the lettering of the game map** (L-3, M-3, J-7, K-7) are partly a guess.

## What the checks print, and why it is no finding

- labels: they count the names of the four ways to Arrapago Reef, which the finished map replaces by signs; so nothing lies on Aht Urhgan Whitegate. The two names of Alzadaal Undersea Ruins and The Arrapago Islands lie over water: the land has no room, or the name is that of the islands as a whole.
- reach: z27e, z27g and the middle basin are joined to the rest by drops only (handoff nw-island).
- doors: _273, _278 and _279 open into covered ways, whose sides the check takes for walls. _271 is a gate people pass through. _274 and _275 are lids in the ground.
- lint: coasts that run out at the frame, and ledges that end in the open.
- drops: the tallest, 4.3 yalm at 841,1256, is at the spring in G-10; all others printed are under 2 yalm. I read the first 28 of 66 and did not look at each on the map.
