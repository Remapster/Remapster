# Decorator, map 108/0 Konschtat Highlands, round r0

This run answers five remarks, two findings and the regeneration ticket. Everything else is as it was.

## Remarks
- **trees-bare**: all six trees are bare, each with its foot where the remark puts it, 62 to 70 px high. I used `tree-bare-3` for all, as the ticket names it for this map; they differ a little in size and some are mirrored.
- **crag-front-view**: the Crag of Dem is the stencil `crag`, in its own size, the middle of its foot at (1200, 954). The old outline and its two inner lines are gone.
- **crystal-ridges-as-chains**: both ridges are chains through the points given. The one in J-7 has one point more, see below.
- **rock-off-road**: rock-7 is 8 px west and 3 px up. The road runs past it unbroken.
- **crag-leader-crossing**: the name is at y 1064 and the leader bends at (1376, 1064). It crosses the cliff near (1355, 1044), away from the corner.

## Findings
- **F001** and **F002** are fixed. For F002 the finding asked for the name higher and the remark for lower; the remark counts more.

## Unsure
- **The chain in J-7 begins at the Crag, not at x 1280.** I added the point (1258, 880) before the two given. Without it an opening of some 23 px was left between the Crag and the chain, though the ridge is solid there in the game. If the editors want only the two points, take the first one out. The wall under the chain still begins at 1280; the handoff tells the cartographer.
- tree-5 and tree-6 stand close, and the top of tree-6 touches the trunk of tree-5. Their feet are where the remark puts them.
- `svgq.py leaders` still reports the leader of Crag of Dem: it crosses the road and one wall, as on the game map.
- The windmill is still a small drawing of my own, as there is no stencil for one. A sail of the one at (798, 800) comes very near the road.

## Checked
- The road in the south-west shows to its end at (782, 1305) with the new height tone.
- All six labels are clear, and `decor-check` finds nothing.
