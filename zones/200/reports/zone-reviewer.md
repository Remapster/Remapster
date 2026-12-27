# Zone review r1, zone 200 (Garlaige Citadel)

F001, F002 and F003 are fixed. Nothing new. In this review I looked at 200/1 and 200/14, which changed, and compared them with 200/2 and 200/3.

## What I am unsure of

- **Passage 200/3 to 200/14, at (1280, 1056) on both.** The 3D view shows a solid brick wall across the way, and the game map draws a line there on both maps. `passages.json` joins the floor through it, and both maps are drawn open. I left it so (E-01). The data I have does not say whether people walk through this wall. An editor who knows the place should confirm it.
- **The three rock mounds on 200/16**, at (864, 928), (994, 928) and (1186, 992). Each has a closed line round it, as on the game map. The walkable floor runs up onto them without a break, perhaps over the low corner of each (north-east, south-west and north-west), while the 3D view shows a step of 3 to 4 yalms behind that corner. Some holes of 200/1 and 200/2 lie right above the mounds. If people can climb up there, the line needs an opening. I raised nothing.
- **The two exits to Sauromugue Champaign** now both fade out along the bend, as 200/2 did from the start. If the editors would rather see the bend with full walls, both maps have to change.
- **The broken stairs on 200/1, at (1056, 941).** The decorator notes a block of rubble at the west wall, 1.0 yalm high, by which people may be able to climb back up. The stairs on 200/2 look the same in the 3D view. If it works in the game, the red arrows are wrong on both maps. Only a check in the game settles it.
- **Size of the red arrows**: 56 by 20 px on 200/1, 47 by 16.8 px on 200/2. I let it pass.
- **The door between 200/2 and 200/3**: the way past it has dashed sides on 200/2, at (992, 1230), and solid ones on 200/3, at (800, 944). compose chooses this by what lies over the way, so I raised nothing.
- **200/14 has no "Map #" line** under its title; the other four have #1 to #4. Its number is empty in the data, and the numbering of maps is still under discussion (E-04).

## How I checked

In r0 I looked at every map whole beside the game map, then closer, and compared the passages by position. That no floor is missing or doubled I judged by eye from `zone.webp` and the maps, not by a computed comparison. The middle of each of the 27 holes on 200/1 and 200/2 lies over walkable floor of 200/16; that I did compute.
