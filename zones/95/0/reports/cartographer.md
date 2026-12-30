# Cartographer's report, 95/0, r0 of the run of 2026-12-30

`drawing.svg` is unchanged in this run. What the two remarks ask for, and what the original 115/0 changed, was in it already. I checked each place and brought the handoff up to date.

## Remarks

- **balga-tunnel-ledge**: met. `ledge-101` closes the mouth from wall to wall at x 860, on the edge of the bank in the height map. In 3D the bank stands across the whole mouth. The tunnel is as it was.
- **horutoto-towers-as-115**: met. At (816, 528), (752, 1360) and (1216, 1024) there is plain floor, with no ring, room or stairs. The tower drawings are the decorator's.

## Not carried over from the original

- `floor-1`, J-8 (1311, 1008): here already. The rock is closed (`wall-90`) and the floor has its hole.
- `wall-1`, G-5 (857, 600): here already. The wall meets the ledge `ledge-102` at (849, 602).
- `wall-48`, `wall-51`, `wall-54` and the three tower groups: gone here too, as the remark on the towers asks.
- The rest of the list is in `decor.svg` and `labels.json`, which are the decorator's.

## As in the last run

The new way to Fort Karugo-Narugo [S], the three ways closed by Yagudo gates, the nook at the Port Windurst gate and the stone tower in place of the outpost stay as they were. So do the reasons for leaving out craters, barricades and small Yagudo towers; they are in the handoff.

## Checks

`svgq finish`: lint, reach and doors are OK. Reach still finds the tunnel at G-9 cut off; the handoff marks it as meant, because of the ledge the remark asks for. One check is not OK:

- **drops**: 22 without a line that the original does not have. The tallest, 5.7 yalms, is at the fort gate, as are the next two. The others are at most 2.1 yalms high and 14 yalms long. I read them in the list and did not look at each on the pictures.

## Unsure

- With its exit gone and the bank in front, the data shows no way into the tunnel at G-9 on this map. E-11 would leave it out. It stays because the remark says so; an editor may want to decide.
- The opening at the fort gate is drawn 8 px wide, the door is 6.4 px, so that it stays visible between its two lines.
