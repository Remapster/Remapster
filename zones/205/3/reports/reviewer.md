# Review of 205/3, Ifrit's Cauldron, regeneration ticket #1055, r1

r1: all 29 listed cells looked at. F002 (missing free-standing rock) and F003 (ledges that stopped short) are fixed. No new finding, none open. In r0 I looked at all 32 cells.

F002 and F003 lie on F001 but are other points, so I did not mark them as duplicates.

## The change asked for

tunnel-drop-g7 is followed. ledge-17 crosses the tunnel from wall to wall, and the small red arrow points west across it, clear of the pit. The height map falls there from about 1.1 to -0.9.

## Routes

- Passage to map 15 (K-7) to the north chamber, by J-7, J-6, I-7: open. Cleared up: nothing on the way is a drop.
- North chamber to the small chamber, by H-7, G-7: open, then the one-way drop. The arrow says which way it goes.
- Small chamber to the south chamber, by F-8, G-8, G-9: open; people walk round the pit.
- South chamber to the passage to map 16, by G-9, H-9: open.
- South chamber to the south passage to map 2, by G-9, G-10, H-10: open.
- South chamber to the south-west passage to map 2, by F-10, F-11, E-11: open.
- Back from the south chamber to the north chamber: not possible on this map, because of the drop at G-7. The arrow shows it.
- Round the north chamber: raised the rock near (1047, 828) in r0; wall-18 now shows it, and people can walk round it.
- Along the shelves of both chambers: raised the short ends of ledge-7, ledge-8, ledge-9 and ledge-10 in r0; walked again in r1, they reach the ends of their drops and leave each tunnel mouth open.

## Checks

- lint: 14 loose ends; all open ledge ends. They are meant: see the handoff shelf-ledges.
- reach: nothing cut off but the two closed shelves, which the handoffs explain.
- doors: `_5p4` lies about 60 yalm under this map. Nothing is missing.
- drops: 44 beside walked floor have no line. I looked at the tallest and at the ledge ends, not at each one.
- labels, leaders, decor-check: clean; the map has no labels.

## What I am unsure of

- **Correction to my last report.** It accepted the open ledge ends as slopes. Measured every 3 to 4 px, four of them were not. They are drawn on now.
- **Hollows in the floor.** stops.geojson has unseen walls round three, near (1179, 804), (804, 1126) and (805, 1181). If people are stopped there in the game they may be pits (W-12). Nobody has tried it; the cartographer's handoff small-hollows asks the editors.
- **The crack at (1056, 814) to (1075, 831).** It is about 3 yalm deep and 4 px wide. The game map leaves it out and stops.geojson has nothing there, so I did not raise it. An editor could try whether people can cross it.
- **Ways up onto the shelves.** 14 shelves are open at an end, so the map suggests people can get up there. With the ledges longer, those openings are smaller. Nobody has tried them in the game; if people can only drop off, the decorator's reason for no arrows (no-arrows-shelf-ledges) needs another look.
- **Map 5** is not in this folder, so I did not compare its ledges with these.
