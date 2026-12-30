# Ru'Aun Gardens, round r0

Run for a regeneration ticket (#92: the numbers under the exits' names). The drawing goes on from the last run; one line changed. There was no feedback.

## This round
- F004, fixed: wall-130, the covered edge under the outer walkway of the north-east group, is one straight line of two points, 1246,713 to 1251,705. Its copies in the other places have a small bend too, but it lies under the wall and does not show in the preview, so they stay.
- The ticket itself is about the names of the exits, which are the decorator's (F005). I moved no wall for it: the ring stays as the game map has it.
- The rest of this report is from the last run (2026-12-27) and still holds.

## How it is drawn
The four side groups are one group turned by 72 degrees, and each group is the same on both sides of its middle. So are the five landings of the teleport towers and the four outer islands. I drew each part once from the traced lines and the pictures and turned it (`gen.py` of the last run, in `mapgen-artifacts/`; it does not have the change to wall-130). The lines therefore have ids of their own, not the traced ones.

## Moved or left out on purpose
- Footbridges, the crossings of the basins and the thin necks of the outer islands are 1 to 3 px wider than in the data.
- The outer walkway in the north-west is broken, as in the data. The game map draws it whole.
- The basins are pits. The data calls them water; the game map shows filled shapes.
- The areas behind doors _3m2 to _3mb are open courts, so they are street.
- The dome, the five towers and the Hall of the Gods are landmarks: their outlines are in the handoff for the decorator.
- The ring, its spokes and the pipes have paler lines, since nobody walks there.
- Posts, slabs and the canopy before the shrine are left out.

## Checks
- `lint`: the loose ends are ledges that end where a flight of stairs or a slope begins.
- `reach`: it says OK only because the handoff marks the whole map as meant, so look at its list again after a change. The islands float and people teleport, so exits are not joined. It also counts floor under a walkway or bridge as cut off.
- `doors`: it finds no line at the doors; they stand in the open.
- `drops` still stops with an error on this map, because one polygon in `walkable.geojson` (piece 228, at 1083,632) crosses itself. In the last run I ran it with that shape repaired in memory (`drops.py`), with the gardens trim, on the east, south and north-west parts. What I looked at there is posts, statues, stairs and structures nobody walks on. On the undercourts trim I ran it for the south part only.

## Unsure
- Whether the basins should be water.
- Whether the broken walkway should be whole, as on the game map.
- Whether the outer islands should be natural ground while the other islands are laid floor; both have grass and paving.
