# Decorator, map 72/4, round r1 (regeneration ticket)

## Round r1
- **F010**: There is a second label "Silver Sea Remnants", type door, west of the south way: right-aligned, its text from x 797 to 1004, middle at y 1122, with no arrow and no leader. It is clear of the west chamber and the way's wall (10 px), and lies between two horizontal grid lines. map.name is unchanged.

## Round r0

No open findings. Three remarks, all followed.

- **no-drop-low-hall**: The arrow drop-1 was already gone from the file I was given; I checked that no one-way arrow is left in the decor or the preview. The ledge line runs through without a gap.
- **stairs-full-width**: The five stair lines now run from x 1014 to 1034, at y 1110, 1115, 1120, 1125 and 1130 as before.
- **platform-stencil**: The three platforms are the stencil teleporter-aht-urhgan, upright, 20 px square, with their middles at (982, 950), (1066, 950) and (1024, 923). The old squares teleporter-west, teleporter-east and teleporter-middle are out. The new ids are platform-west, platform-east and platform-middle.

## As before
The four column bases and the label map.name are unchanged. There is no water.

## Checked
The preview beside the texture map and the game map. decor-check and labels report nothing.

## Unsure
- stairs-full-width goes against the earlier F002. In the texture the treads fill only about x 1018 to 1030; the height map climbs over the full width. I followed the remark.
- If compose also puts the name under the title (F004), map.name is one too many. The label at the south way stays either way.
