# Ru'Lude Gardens, 243/0: surveyor, round r0

The map has two trims. The cover passes: plaza 99.4%, below 98.0%, all floor 98.1%.

## The trims

- **plaza**: the plaza and its courts, the audience hall's upper floor and the palace, as the game map draws them. Everything more than 3 yalms over the floor is cut.
- **below**: what lies under those floors. These are the six embassy rooms (431 to 436) with their back passages, 9 yalms under the plaza, and the hall's lower floor under its gallery. The plaza is cut away over the rooms.

In both trims:

- The outer ring, the arc and the free-standing platforms are kept whole. The game map draws them, and there is no floor under them.
- Trees and shrubs are dropped, so that the planted beds show.
- The black boxes round the rooms are dropped. They hid the rooms' floors.

## The regeneration ticket

The ticket asks for the pit fill (W-12) on open shafts and pits nobody can walk on. Its example is on map 166; I looked for the same here. The trims did not have to change: both already show these places.

- **Two pits in the audience hall**, beside the big staircase: 5 yalms deep, railed, no walkable floor in them (handoff `hall-pits`).
- **Five openings between the walks of the Quadrangle**: no ground under them, only open air (handoff `quadrangle-openings`).

The fill itself is the cartographer's. The fountain's basin and the planters are no pits. The gaps inside the oval and in the exit hall are not listed either: they are space round the buildings, not holes in a floor.

`trim.json` is the same as in the last run. In the handoff `black-boxes` the three positions are now in map units; the brief had converted two of them wrongly.

## Remarks and findings

There were no remarks and no open findings. The findings in the folder are about an older drawing.

## Unsure

- Whether W-12 covers the five Quadrangle openings, which have no bottom. The style guide page with W-12 (`walls.html`) is not in my folder, so I could not read the rule.
- That nobody can get into the two hall pits comes from the data and the 3D view. It was not tried in the game.
- Beside rooms 431, 433 and 435 the data has three strips of floor (about 108 square map units together) that no trim shows. Their only floor was the black boxes, and they lie outside the rooms' walls. I take them for no floor, though the data says players reach them. They are why below passes only narrowly.
- The oval ring round the hall has gaps at the north and south, where it passes over the way. The game map draws it whole.
- Rooms 431 and 433 show 94% of their floor. The low arch of the entrance hides most of the rest.
