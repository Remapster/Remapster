# Report: 76/1 Silver Sea Remnants, r0

## Round r0, regeneration ticket of 2026-12-31
- ticket-2026-12-31, done: the two sides of every doorway now stand 8 px apart, 4 px to each side of its middle. They were 10 px apart. At H-6 (1024,800) they are on x 1020 and 1028.
- This holds for all 42 doorways, also the four between two chambers side by side: (800,1024), (864,1024), (1184,1024) and (1248,1024).
- The ends of the walls and the floor moved with the sides. All ids are kept.
- Nothing else was changed. The necks are still 6 px long.

The whole map is drawn: one level, laid floor, straight built walls, no exits, no rooms.

## Done on purpose
- Every chamber, corridor and hall is ruled straight from the traced lines. Small bumps, niches and the stubs at sealed doors are left out.
- Doorways have their true width, 8 px between the middles of the lines. The game map draws most as wide as the corridor.
- The two walls at a doorway stand 6 px apart everywhere (4 to 6 px in the data), so that the lines do not run together.
- The screens in three southern chambers are drawn as crosses, though the game map leaves them out: they are nearly 8 yalms high and people walk round them.
- Single columns, the low plinths and the basin are left out, as on the game map. `measure drops` lists small drops of up to 1.6 yalm; those looked at lie at the bases of columns.
- The height tone is left as mapgen sets it. The floor spans about 16 yalms, so the preview shows one tone.

## Unsure
- With lines 3 px thick, 5 px of floor show in a doorway, where 7 px did before. That follows from the 8 px asked for.
- The screens: an editor may prefer the chambers empty, as on the game map.
- The single columns: about 10 to 12 square yalms each at the base, just over the size below which a post is left out (W-08).
- The floor climbs from -16 to 0, but no difference in tone shows it. Only the stairs will.
