# Review r0, map 292/105 (Reisenjima Henge)

No findings. The map is one long arena on natural ground, with one closed rim.

- The rim lies 1.4 px on average from the edge of the walkable floor, and 12 px at most from any of its corners, where small teeth of the floor data are smoothed out (W-07).
- `svgq.py finish` lists 14 drops beside walked floor with no line. The 3D views in I-4, I-9, G-10, I-10 and I-12 show bushes there, on smooth grass. I judged those in I-11 by the same row of bushes in the texture.
- The bank outside the rim has no floor. It rises to about 15 yalms and nobody gets to it. That fits the cartographer's handoff `bank-is-no-floor`.

## Routes

The map has no exits, passages or named places, so I started on its only floor.

- North end to south end: H-3, H-4 to H-12, H-13. Open all the way, nothing across it. Nothing raised.
- Round the rim: G-3 to G-13, H-13, I-13 to I-3, H-3. Closed all round; no spot reads as an opening. Nothing raised.

## Unsure

- **The bamboo grove.** In the 3D view, bamboo and bushes stand all round the arena, just outside the rim, and are the only landmark. The map does not show them, so a player does not see why the arena ends. T-06 allows only scenery that the game map draws, and this map has no game map, so I raise no finding. An editor may want to decide. The decorator's handoff `bamboo-left-out` says how it could be drawn.
- **The rim itself.** It is an unseen wall, known only from the walkable floor. `stops.geojson` confirms it on five short pieces. Nobody has tried the rest in the game.
- **Other arenas of the zone.** If one has the same shape, T-07 wants the same drawing. This folder has only this map, so I could not compare.
