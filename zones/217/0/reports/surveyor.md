# Surveyor, map 217/0 (Abyssea - Vunkerl), r0

One trim, `field`, taken from the original (83/0). Cover passes: 99.1 % of the trim's floor, 98.2 % of all floor.

## What I changed, and why

- **The sea is no longer counted as floor** (`notfloor`, `se_lw_fl*`). The data counts its painted surface at -1 yalm as walkable, also under the cliffs. The game map draws water there. This takes 17614 square map units out of the count. With the sea in it the cover was 80 % and could not pass, since the cliffs hide the sheet under them.
- **Level 1 added to the target, in the box of the inlet.** The sea took level 0, so the coast and bridges became level 1. The trim I started from did not target them and cut both sea bridges away (H-6 and I-7). They show again.
- **Two operations removed.** The `keep` of `0:567` and `0:568` was for the tunnel behind the eastern fort; here these ids are parts of two other forts, which another `keep` covers already. The `cut` for the tunnel to Rolanberry Fields [S] had no tunnel left to open. The cover is the same without them.
- One `why` reworded, as it named an exit that is gone.

## Remarks and findings

None were given.

## Unsure

- The low shore, causeway and lighthouse in the north-east: the data calls them reached, the game map does not draw them. I saw no way down, but did not prove there is none.
- The rows of the table with camp objects only (such as 4 to 8 and 10 to 13) were not looked at one by one. They need no change of the trim: the cover passes there.
- 1.8 % of the floor is hidden, mostly at the foot of sea cliffs, under tunnel walls and under fort gates.
