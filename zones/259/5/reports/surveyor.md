# Survey of 259/5, Rala Waterways [U], round r0

The south room, its way east and the floor at its gate are in this map's data now (#1015). The trim shows them whole, and `trim.json` did not have to change.

## Trim

One trim, `waterways`: no walkway lies over another. The cover passes: 99.94% of the target is visible.

- `cut` 3 yalms over the floor: ceilings, vaults, door arches.
- `notfloor` and `drop` on `kiarch01`, `02`, `03`, `04`, `07`: roof beams and posts 5 to 16 yalms over the walkways.
- `notfloor` and `drop` on `sizai01`: planks leaning at the sides of the middle hall.

"Floor no picture shows" lists six patches of these beams and one of real floor: the walkway at 328 to 336, 264. Its planks belong to the gate in map 14's cut. Both are in the handoff.

The wall lines were previewed with the default settings; nothing needed changing.

## What the ticket asks to check (map units)

- **Outline.** Hall 258 282 to 286 310, platform 264 288 to 280 304, way east between y 294 and 298. It has the shape the game map draws. The drawing itself is not in this folder: the cartographer compares it.
- **Stairs.** Their foot is at x 312 (px 1248), and the walkable floor ends there. That agrees with the remark south-stairs-shut. The cut takes the upper steps away from about 316; they were not kept, as the remark wants nothing drawn there.
- **Gate.** The floor runs through door `_77v` without a break. The planks are missing from the picture and from the whole zone's 3D as well, so they are probably part of the moving door.

## Handoff

`south-room-missing` is gone. New: `south-room-measured`, `south-stairs-foot`, `south-gate-open`. `beams-no-floor` names the pieces by the brief's new numbers.

## Remarks and findings

None for this role in this round.

## Unsure

- **The channel at the south gate.** channels-run-on-beside-the-ways lists 15 places, and this gate, at (1088, 1120) px, is not among them. The channel goes on beside the walkway here too. The cartographer or an editor decides whether it is drawn the same way.
- **The chamber east of the south-east room** (320 to 351, 319 to 337) is still in no map's cut; only scraps of its floor are, in this one. This map's game map does not draw it.
- **The ground under the walkways** is green on the game map, but the data has hardly any water there. Whether it is drawn as water is for the later roles.
