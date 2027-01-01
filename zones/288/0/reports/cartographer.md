# Escha - Zi'Tah (288/0), round r0

One new remark, no findings for this role. The whole edge of the floor moved in, mostly by 5 to 10 px. Ponds, trunks on the floor and the two tunnels are as they were.

## Remarks

- **ticket-2026-12-31**, the edge: done. I checked it with the height map and in 3D.
  - A steep bank about 2 yalm high runs along nearly every way, 5 to 10 px inside the old line. My own test on the height map, with slopes up to 50 degrees and some room for the body, found no way up it. `reachable.geojson` says the same.
  - Behind the bank there is no wall in most places. The ground runs on and rises slowly. So W-05's rule for a low shelf at the foot of a wall does not fit, and the old line stood on ground nobody gets onto.
  - My last report said the old line stood on a steep second rise. That was wrong for most of the edge.
- **ticket-2026-12-31**, the leader for Qufim Island: the decorator's. The handoff says where the tunnel and the wall stand now.
- **hollows-with-water**: done in the last run and kept. No pond line has moved.

## How it is drawn

- `scratch/edge.py` makes floor and walls from `reachable.geojson`: smoothed, on whole px, with the same points for both. All wall ids are kept.
- Ways under about 7 px are drawn a little wider than the data, so that floor shows between their lines. All are about 8 px or more from line to line.
- Blind gaps behind trunks are closed (W-07).
- The drawn floor is about a quarter smaller than before.

## Differences from the game map

- Its floor colour reaches to about the old line. Ours ends at the bank, as the data has it (M-03).
- The east clearing with its way and the two tunnels are drawn; the game map leaves them out.

## Left out on purpose

- The ground on top of the bank, arched roots, crystals and all level 1 pieces.
- The hollow trees' trunks on the ways at F-7, F-9 and H-11: the way runs through them.
- The dark rings on the floor (see the handoff).

## Checks

- `lint`, `reach` and `doors` are clean. Every way is open and all markers in the brief lie on the floor.
- `drops` lists 745 places with no line. I did not go through them one by one; I looked at the new edge over the height map on the whole map.

## Unsure

- Three markers stand at or past the foot of the bank: portal 1 at (715, 1204), and pops at (1295, 1600) and (1418, 1475). The floor has a small bay for each. Either the places are not exact, or people can get up there.
- No one has tried the bank in the game. To take the move back, use `out/drawing.svg` of the commit before this run.
- Whether people walk round the three small ponds or wade through them.
- Whether the two tunnels are open in the game, and whether the east clearing can be reached there.
