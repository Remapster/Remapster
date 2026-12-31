# Ru'Aun Gardens, round r0

Run for a regeneration ticket: the cartographer's feedback changed on master. The drawing goes on from the last run. There were no findings.

## This round
- Remark hollows-with-water, done: the mark `data-pit` is off all 60 closed lines it names, so compose no longer fills them brown. No line moved, and no wall, bridge or platform changed. The basins now show the bare paper colour until the decorator fills them.
- The handoff entry `basins` now tells the decorator to fill each with `rm-f-pond` (S-03). It takes back what it said about pits, and says that it goes before the surveyor's entry `black-pits`.
- The rest of this report is from the earlier runs (2026-12-27 and 2026-12-30) and still holds.

## How it is drawn
The four side groups are one group turned by 72 degrees, and each group is the same on both sides of its middle. So are the five landings of the teleport towers and the four outer islands. I drew each part once from the traced lines and the pictures and turned it (`gen.py` of the first run, in `mapgen-artifacts/`; it does not have the change to wall-130, and still marks the basins as pits). The lines therefore have ids of their own, not the traced ones.

## Moved or left out on purpose
- Footbridges, the crossings of the basins and the thin necks of the outer islands are 1 to 3 px wider than in the data.
- The outer walkway in the north-west is broken, as in the data. The game map draws it whole.
- The basins are ponds, by the remark hollows-with-water. The game map shows filled shapes there, not water.
- The areas behind doors _3m2 to _3mb are open courts, so they are street.
- The dome, the five towers and the Hall of the Gods are landmarks: their outlines are in the handoff for the decorator.
- The ring, its spokes and the pipes have paler lines, since nobody walks there.
- Posts, slabs and the canopy before the shrine are left out.

## Checks
- Basins, this round: all 60 lines are closed, and every spot in the brief's table "Hollows with water" lies in one of them. No floor lies in them but for slivers under 4 square px at the footbridges' edges, in 10 of them, which the wall line covers. I compared the preview before and after at all 60.
- `finish`, this round: `lint` lists 78 loose ends and `doors` 13 doors with no line; I did not go through them again, as no line moved. `drops` stopped with the error below.
- `lint`: the loose ends are ledges that end where a flight of stairs or a slope begins.
- `reach`: it says OK only because the handoff marks the whole map as meant, so look at its list again after a change. The islands float and people teleport, so exits are not joined. It also counts floor under a walkway or bridge as cut off.
- `doors`: it finds no line at the doors; they stand in the open.
- `drops` still stops with an error on this map, because one polygon in `walkable.geojson` (piece 228, at 1083,632) crosses itself. In the first run I ran it with that shape repaired in memory (`drops.py`), with the gardens trim, on the east, south and north-west parts. What I looked at there is posts, statues, stairs and structures nobody walks on. On the undercourts trim I ran it for the south part only.

## Unsure
- Whether the broken walkway should be whole, as on the game map.
- Whether the outer islands should be natural ground while the other islands are laid floor; both have grass and paving.
