# Survey of 259/3, Rala Waterways [U], r0

This run is for the regeneration ticket on the north room and its way east (#1015). **`trim.json` is unchanged**: its one trim, `waterway`, already shows the new floor.

## The north room on the new data

- The room and the corridor are floor of this map now, at 5.8 yalm like the walkways. The room is (183.8, 215.8) to (200.2, 232.2); the corridor runs east to u 232, v 221.8 to 226.2. Both show whole in the trim.
- The outline of the traced lines agrees with the floor data and the game map to about a map unit.
- The floor ends at the foot of the stairs, at u 232 (928 px). That is where the remark north-stairs-shut, in the cartographer's feedback, closes the corridor. The position needs no change.
- The trim cuts the stairs from about u 235.5. The lowest steps stay in the picture. I left them: they are one mesh with the rest of the stairs, and nothing is to be drawn there.
- Under the door south of the room, v 238 to 242, the picture shows the canal bed although the floor data runs through.

`handoff.json` said that this floor was missing and a passage to 259/0. That is corrected, and the notes on the stairs, the door and some clutter are new. The notes on the roof timbers no longer name pieces the brief does not list any more.

## The trim

- `cut` 3 yalm over the floor: roofs, vaults and arches.
- `cut` at 10.8 yalm: pieces of vault and arch over the canal that the first cut left.
- `notfloor` for `kiarch01`, `kiarch03`, `kiarch04`, 10.8 to 17 yalm: tops of roof timbers.

The cover passes: 99.96% of the trim's target, 99.83% of all reached floor. Wall lines use the default settings.
There was no feedback for the surveyor and there are no open findings.

## Floor no picture shows

Four pieces of walkway at the gates (north and south of the west crossing, north of the east crossing, the east end) have floor in the data but no walkway in the 3D data of this map. No trim can show them. The three inner doors have the same gap, 3 to 4 map units long.

## Unsure

- That nobody can climb the stairs comes from the editor's test in the game. The 3D view shows ordinary steps going up into the dark; the floor data only confirms that the floor ends at their foot.
- The canal has no water surface in the pictures. That it is water comes from the green of the game map and the brief's table of hollows.
