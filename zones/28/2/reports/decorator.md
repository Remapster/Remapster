# Decorator, map 28/2, round r0

No remarks and no findings were open for the decorator. The run is for a regeneration ticket.

## Changed in this run
- The floorplan now has a wall line across each of the four ways closed by rubble. The rocks there lay on the line at (1280, 812) and close to it at (1152, 1330), so they moved behind it. At (1280, 700) and (1280, 1345) they stay before the line; a few were made a little smaller, so that no rock touches a wall or another rock.
- The fallen slab at (815, 832) is as it was, with no line.
- The dark stubs at the south crossing (F001) are gone in the preview. The note about them is out of `handoff.json`.
- The low platform in the great hall has lost its line (F003). Its two short stairs stay and show the step.
- Labels, other stairs, small shapes and furniture are unchanged.

## Drawn
- **Landmarks**: the 12 small shapes beside the two ways to the great hall, as the game map draws them, on the door niches of the data.
- **Stairs**: every flight the cartographer listed, with the steps measured in the height map. The treads stand 4 or 5 px apart, so a flight has fewer than in the game. Those on ways nobody reaches are paler.
- **Rubble**: at the four blocks (1280, 812), (1280, 700), (1152, 1330) and (1280, 1345), and the fallen slab at (815, 832), which leaves the middle of the way open.
- **Furniture** that people walk round: tables, desk and shelves in the six halls, shelves in the store room, chests in the inner hall, desk and raised seat in the great hall.

## Not drawn
- **Labels**: the game map prints no names and the brief lists no exits, so `labels.json` is empty.
- **Water**: there is none.
- **Pillars** in the halls, and the small clutter in the west part of the store room.

## Unsure
- The game map leaves the halls empty. If the furniture is too much, the ids `table-*`, `desk-*` and `shelf-*` can go without harm to the rest.
- The game map draws the way at (815, 832) plain. The rocks there (`rubble-w-*`) could go too.
- The rubble at the crossings is simplified and moved a few px, to keep the wall lines and the dashed lines clear.
- The small shapes stand up to 4 px west of the game map's, to fit the niches. I looked at two of the niches in 3D, both with a closed door.
