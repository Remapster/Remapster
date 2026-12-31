# Review r0, map 292/105 (Reisenjima Henge)

No findings. The map is one long arena on natural ground, with one closed rim and a bamboo wood all round it.

- **The remark `bamboo-round-the-rim` is followed.** The wood closes round the arena on all four sides, in the bamboo stencil, and no plant touches the floor or the rim. 3D views to the north, east, south and west show bamboo on each side. The outline `wood.rim` (x 676 to 1374, y 156 to 1888) fits the crowns the surveyor measured (x 672 to 1376, y 152 to 1896).
- The few darker plants are one of the four tints compose gives a wood, not a fault.
- `svgq.py finish` lists 14 drops beside walked floor with no line. New 3D views in I-10, I-11 and I-12 show bushes on smooth grass there; I-11 had been judged from the texture only. For I-4, I-9 and G-10 I rely on the last run's 3D views and the texture.
- The bank outside the rim has no floor. It rises to about 15 yalms and nobody gets to it, which fits the cartographer's handoff `bank-is-no-floor`.
- The rim's lines are as in the last run (`drawing.svg` is the same file), so its measurement then still holds: 1.4 px on average from the edge of the walkable floor, 12 px at most.

## Routes

The map has no exits, passages or named places, so I started on its only floor.

- North end to south end: H-3, H-4 to H-12, H-13. Open all the way, nothing across it. Nothing raised.
- Round the rim: G-3 to G-13, H-13, I-13 to I-3, H-3. Closed all round; no spot reads as an opening, and the wood now shows why the arena ends. Nothing raised.

## Unsure

- **Maps 292/104 and 292/106.** The remark names them as the pattern, and the decorator asks for a comparison of the wood's depth and density. They are not in this folder, so I could not compare; somebody should lay the three side by side (T-07, Z-01).
- **`settings.json`.** It changed on master for this run, but neither the file nor what changed in it is in this folder. I cannot say whether that change is in the map.
- **The rim itself.** It is an unseen wall, known from the walkable floor. `stops.geojson` confirms it only on short pieces (last run's check). Nobody has tried the rest in the game.
