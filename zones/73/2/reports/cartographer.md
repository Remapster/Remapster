# Zhayolm Remnants, map 73/2: cartographer, round r0 (regeneration ticket)

The drawing of the last run stays, with two changes.

## Remarks
- lower-ends-unreached: done. The two walls are split at the points the remark names. The outer walls of the curved lower ends are pieces of their own with `data-unreached="1"`: wall-18 in the west, wall-20 in the east. The hall's walls (wall-t4abaa and wall-17, wall-t73642 and wall-19) and the two ledges keep full strength. The floor stays.
- The ticket's reason (#323) asks about the same spot. The remark says that the floor stays, so it is not taken out; the paler lines show that nobody gets there.

## Findings
- F001: fixed. The twelve doorways have 10 px between the end points instead of 8, so 7 px stay clear.

## Checks
- `lint` finds nothing. `reach` names the main floor and the two lower ends, all three meant. `drops` finds none beside walked floor without a line near it.
- `doors` says "no line" at the four doors of the data: the wall ends lie just outside the strip it searches. In the preview all four are open.
- In the preview the pale walls end on the ledge without a gap.

## For the decorator
- The red one-way arrows of the last run (one-way-hall-nw, one-way-hall-ne) say that people can drop down. By the remark they cannot, so the arrows should go. That is in the handoff.

## Unsure
- The east end was not walked in the game. The remark and `stops.geojson` treat it like the west one.
- F002 says that map 73/7 has the same hall with a red arrow across its ledge. If it is the same place, W-05 carries the tries in the game over to it. I cannot see that map from here; an editor may want to look.
