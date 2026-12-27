# Sacrarium, map 28/2: cartographer, round r0

There were no remarks and no findings. The whole map is new.

## What I drew
- All walls are built and straight, as the ground is laid stone everywhere. Small pillars and side recesses are left out.
- Doorways have their measured width, narrower than the corridors.
- The rock doors, the store room and the hall south of them are on the map, though the game map leaves them out.
- At the two crossings the upper way has solid edges and the low way is dashed under it.
- What nobody reaches beyond the rubble is drawn to the end of the data, with paler lines.
- The eight squares at the junctions are pits.
- Two ledges are not among the wall lines I was given or on the game map: the front of the platform in the great hall (1.2 yalm) and the short pieces beside its stairs. The ledge in the store room (2 yalm) was traced.

## Left out on purpose
- Furniture, shelves and the fallen slab in the north way.
- The 12 small shapes beside the ways to the great hall. I looked at one of the recesses there in 3D and it holds a closed door. The data has no floor behind any of them.

## What the checks still list
- `lint`: the narrow door frames beside corridor walls, and the open ends of the data.
- `reach`: the parts nobody reaches, now marked as meant.
- `doors`: `_0rw` and `_0su`, 1 px boxes in the wall beside the rock doors.
- `drops`: mostly furniture; the rest is rubble and the fallen slab.

## Unsure
- Pit or plain floor: the squares at the junctions are only 2 yalm deep, and the brief also lists them as floor nobody walks.
- The unreached ways go further than on the game map, which draws only their first part.
- The floor has one tone nearly everywhere, though the ways at the crossings lie 8 yalm above and below the main floor. I left the heights for the tone as mapgen sets them.
- The rubble has no line across the way. Without rubble drawn there, a player sees only the paler lines.
