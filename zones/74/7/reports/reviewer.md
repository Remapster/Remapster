# Review r1 after remark platform-stencil, 74/7, Arrapago Remnants

F004 is fixed: the name Alzadaal Undersea Ruins stands once at each side teleporter. The remark stays followed: five platforms with the stencil teleporter-aht-urhgan, 20 px square, at the places it names. Nothing new. F003 (compose, low) stays open for the dark stubs under the ledge.

## Routes

- North chamber to the west teleporter, H-7, G-7: open through both necks. The name stood twice (F004); now once, beside the chamber.
- North chamber to the east teleporter, H-7, I-7: the same on the east side.
- North chamber to the great hall, H-7, H-8: open, stairs in the middle corridor. The two platforms in the hall have no name, as the data gives no other zone for them.
- Great hall to the machine's ring, H-8, H-9: the ramp is open and ends over the pit. The ledge beside it is closed; the pale part below reads as out of reach.

## Unsure

- **The handoff teleport-names is a little out of date.** It says mapgen's names stand below the chambers, at y 960 to 1000. Since the decorator's labels went out, mapgen puts them beside the chambers, at about y 942. The map is right, so this was not raised.
- **Four pillars on every platform.** The texture shows posts at three of the five. The remark asks for one stencil on all, so this was not raised.
- **The pit in the machine (H-8/c4).** Drawn as a pit (W-12), as before: the data shows no way on from its bottom.

## Checks

- Lint, labels, leaders and the decor check are clean. The labels check reads labels.json only and does not see mapgen's names.
- Reach lists the north part, which is meant: the map has no exits, people come by teleporter.
- The doors check lists only _22i, a lid in the floor.
- The drops without a line are the inside of the pit, fallen pieces and the east platform's posts.
- The map was compared with the texture, the walkable floor and the game map. The 3D view was not used to judge anything.
