# Review 1 (after note narrow-doorways), map 9/10

F001 is fixed, no new findings. Unsure of:

- The doorways are 10 px between the wall ends' coordinates, but the square line ends stick out 1.5 px on each side, so about 7 px of floor shows. All walls here are centred on the floor's edge, so I did not raise it. If note narrow-doorways means 10 px of visible opening, each wall end must be drawn back 1.5 px. I cannot see from here how maps 9/11 and 9/16 do it.
- The fade takes 27 px of each corridor, and the last 8 px or so before a warp are hardly visible. The walkable floor there is real; the map only hints at it. The south corridor keeps 11 px of full wall.
- That players never get past the warps to the hall is a guess in note north-rooms-only; I did not check it.
- The game's map has a title banner and a compass that `map.svg` does not. I took them for ornaments added outside this pipeline's roles.
