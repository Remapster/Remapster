# Decorator's report, 208/1 Quicksand Caves, r0 of the regeneration ticket

- Remark hall-south-drop-arrows: done. One red one-way arrow, K 0.5, crosses the south edge of each hall, pointing south: great hall at (1206, 877), square hall at (694, 1261). Both keep clear of the slabs; the slab tops have none. This replaces the last run's choice to draw no arrows there.
- Labels, exit arrows and the egg rows are as they were. The new ledges touch none of them.
- Still so from the last run: no water, no landmarks and no stairs on this map. Cloister of Tremors is named from `exits.json`, as the game map does not print it.

Unsure of:
- Square hall: `stops.geojson` gives a way back up for some of the drops along this edge. The remark, from tries in the game, says there is none, and I followed it.
- Whether the egg rows are wanted, as the game map does not show them. To remove them, take out the ids `egg-rack-*` and `egg-*`.
