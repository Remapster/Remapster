# Zone review r0, zone 200 (Garlaige Citadel)

Three findings: one medium (200/1, red arrow at the broken stairs), two low (200/1, way past the exit; 200/14, west end).

## What I am unsure of

- **Passage 200/3 to 200/14, at (1280, 1056) on both.** The 3D view shows a solid brick wall across the way, and the game map draws a line there on both maps. `passages.json` joins the floor through it, and both maps are drawn open. I left it so (E-01). The data I have does not say whether people walk through this wall. An editor who knows the place should confirm it.
- **The three rock mounds on 200/16**, at (864, 928), (994, 928) and (1186, 992). Each has a closed line round it, as on the game map. The walkable floor runs up onto them without a break, perhaps over the low corner of each (north-east, south-west and north-west), while the 3D view shows a step of 3 to 4 yalms behind that corner. Some holes of 200/1 and 200/2 lie right above the mounds. If people can climb up there, the line needs an opening. I raised nothing.
- **Which of the two exits is right.** I took 200/2 as the model, because its way ends with the data. If the editors would rather see the whole bend with full walls, 200/2 is the one to change.
- **The door between 200/2 and 200/3**: the way past it has dashed sides on 200/2, at (992, 1230), and solid ones on 200/3, at (800, 944). compose chooses this by what lies over the way, so I raised nothing.
- **200/14 has no "Map #" line** under its title; the other four have #1 to #4. Its number is empty in the data, and the numbering of maps is still under discussion (E-04).

## How I checked

I looked at every map whole beside the game map, then closer, and compared the passages by position. That no floor is missing or doubled I judged by eye from `zone.webp` and the maps, not by a computed comparison. The middle of each of the 27 holes on 200/1 and 200/2 lies over walkable floor of 200/16; that I did compute.
