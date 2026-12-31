# Survey of 77/4, Nyzul Isle (r0)

The map is one storey of halls and corridors, all between -0.2 and 1.5 yalm. One trim shows it all, and the cover passes: 100 % of the target and 99.9 % of the whole floor are visible.

## The trim

`halls` has two operations:

- `cut` above 3 yalm: ceilings, upper walls and door frames.
- `notfloor` from 3 to 17 yalm over the whole map: what the data calls levels 1 and 2. In the 3D views these are cornices round the walls (9 and 15 yalm), the tops of partitions (6.7) and of door frames (4.1). Nothing leads up to them. Without this operation the whole floor stood at 92 %, and strips of cornice stayed along the walls.

"Floor no picture shows" lists 20 places, 852 square yalms. The ten it describes are all cornices at 9 yalm; it gives no positions for the ten smaller ones. The 2988 square yalms of "unreached floor visible" match the share of the cornices marked as not floor, and are no other floor.

The wall lines were previewed with the default settings: 162 lines, no crossings, no loose ends. No setting was changed.

## Remarks and findings

None in this round, so there is no `replies.json`.

## Unsure

- **The door at px (824,704).** It is closed in the 3D scene, but the door list leaves it out. It may never open.
- **Floor behind solid walls.** The data joins G-4 with G-5 and G-11 with G-12, where solid walls stand, and has 13 small slabs behind other walls. I left them in the trim and told the cartographer to close the walls. Three of the slabs I did not look at from inside: px (1224,944), (664,1344), (1064,1264).
- **Partitions and pillars.** Six halls have partitions 6.6 yalm high that the picture does not show from above; the wall lines have them. Of the pillars it shows the bases only, and most have no wall line. `handoff.json` says where they stand.
- **No game map.** There was nothing to compare the shapes with.
