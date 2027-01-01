# Review r0 of 187/0, Dynamis - Windurst

Two findings, both medium and for the decorator. Two names came over from the original that are wrong on this map:

- **Dynamis - Windurst (C-12)** is this map's own name. The exit the brief has there leads to Windurst Walls, so that is the name it should have.
- **Dynamis - Windurst [D] (I-7)** marks a way that the brief does not have here. It should go.

The drawing itself is right, and Heavens Tower stays without its name.

## Routes

No way is drawn open to another zone, so I started on the south shore. I walked it again on the finished picture at zoom 2.

- South shore to the closed gate: H-12, G-12, G-13, F-13, D-13, C-13, B-13. The way ends at a wall across the archway. Raised: the name above the yard is this map's own, and the exit to Windurst Walls there has none.
- South shore to the closed south road: J-12, J-13, J-14, K-14. The way ends at wall-103. Nothing raised.
- South shore to North Auction House: H-11, I-11, J-11. The leader's dot lies on its floor. Nothing raised.
- South shore to the west isle and the closed west road: G-10, F-9, F-8, F-7, E-6, D-6, C-6. The way ends at wall-101. Nothing raised.
- West isle to the ring round the tower: F-7, G-7, H-7. The gold building has no name, as the remark asks. Raised: Dynamis - Windurst [D] beside the ring, a way this map does not have.
- West isle to the north isle: F-5, G-5, G-4, H-4. The hillside is closed at the stone door. Nothing raised.
- North isle to the east isle and back to the south shore: I-4, J-5, J-7, J-8, J-9, I-10, H-10. Nothing raised.

## Cleared up in the review of 2026-12-31

- **West road, south road and gate (C-6/C-7, K-14, B-13).** Nothing is to be seen there in 3D, but `stops.geojson` has an unseen wall that stops people both ways at each: within about 5 px of wall-101, 2 px of wall-103 and 1 px of the gate's wall. The three walls stand right.

## What I am unsure of

- **Canal passage, H-3 and H-4.** It is left out because a stone door stands shut across its mouth in 3D. The files do not say whether the door opens in the event. If it does, the covered way must come back.
- **Low ground in front of that door, H-3 to I-4, about px (1100, 400).** The data shows no way on foot from it back up to the isle, only a drop of 5.7 yalms into it near (1081, 417). In the original people can also come through the canal. Here the drop may be the only way in, and there is no red arrow (E-09). The original has none either, so I did not raise it. Somebody who knows the event could say whether people get there.
- **`reachable.geojson` is no help on this map.** It calls nearly the whole city out of reach and only the closed ways reached, as if the walker had started at the exits that are gone. I judged the large pieces by hand: the forest at D-9 and D-14 is the land around the map, the ring at G-6 is reached by its bridge, and the low ground at I-3 is the point above.
- **Where the way out is.** The brief has the exit to Windurst Walls at (300, 1680), set by hand and not exact. I asked for its name there. Nothing else in the files confirms the place.
- **Checks.** `lint`, `doors`, `leaders` and `decor-check` show nothing to raise. `labels` flags only Dynamis - Windurst [D], which is raised. `reach` names one narrow strip behind the manor at E-5, drawn as in the original. `drops` lists 37 beside walked floor that the original's list lacks. The tall one, at (958, 464), lies over the left-out passage; the others are 1.6 yalms or less, and I did not look at each.
