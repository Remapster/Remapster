# Korroloka Tunnel, map 173/2, round 1

No notes and no findings came with this round.

## Drawn
- Walls follow the traced lines, simplified, with natural (uneven) lines: all the floor is rock or sand.
- The two galleries with their drops to the hall, and the rock bridge between them (floor-L1). The bridge is missing from the surveyor's pictures; its edges are measured from 3D views, so they may be off by 1 or 2 px.
- The shelf in front of the two north tunnels, by the heights: the tracer had no line there.
- The southern passage and the shell cave, which the game's map leaves out. The cave's east wall runs behind the pools.

## Left out or moved on purpose
- The loop past the zone line to Eastern Altepa Desert. A short straight stub stands for it.
- The burrow holes of the shell cave, the stream's tunnel mouths, the rock columns on the gallery edges, and loose rocks and mushrooms on the hall floor.
- The deepest notches of the hall's south wall are drawn a little shallower (x 1240, 1624, 1751).

## Unsure
- Whether the small pools should show: the game's map has none of them.
- The two dashed lines under the bridge: the pictures do not show exactly where the gallery walls run there.
- Three rocks in the hall's bend, near (1385, 1068), (1424, 988) and (1460, 1020), rise 2 to 4 yalms. They have no outline, as on the game's map.

# Round 2

- F006: a short context piece beyond each of the six openings to other maps.
- F001 and F007: the way to Eastern Altepa Desert is a straight stub to y 1040.
- F002: the shell cave's wall and the passage's south wall are one path, `wall-ta16de`; `wall-t13e4d` went into it.
- Left as they were: slighter burrs of the same kind where lines join at (1352, 1005) and (1523, 1011). No finding names them.

# Run of 2026-12-27, round 0 (regeneration ticket #350)

- The two pits at the east end of the hall are now one closed line each, `wall-5` (north) and `wall-t3089e` (south), and compose fills them.
- They have `data-pit="1"`, not the `data-hole="1"` of the ticket. Style guide W-12 names these two pits as its example of a pit, and it ranks before the ticket. In the 3D view their bottom is bare rock, and the walkable data has no floor there.
- The north pit opens into the cave wall, so its line is the wall there. The wall was cut at (1701, 900) and (1730, 900): `wall-t626de` is the part west of it, the new `wall-13` the part east.
- No other closed line in the floor is a hole: the rest are pools and the rock between the passages.
- Handoff: the entry on the bridge missing in the surveyor's pictures is gone, as the trim `bridge` shows it now.
- Everything else is as it was.

Unsure:
- The south pit stops about 10 px short of the south wall, as in the texture map. On the game's map the two nearly touch.

# Run of 2026-12-31, round 0 (regeneration ticket, opened by hand)

- Remark pit-meets-wall: done. The hall's south wall now ends on the rim of the south pit at (1716, 1002) and (1740, 1002), and the floor behind the rim is gone. The rim did not move. `wall-t62aa1` is the wall west of the pit, the new `wall-14` the part east of it.
- Ticket, sides of the ways past the exits (E-02): nothing to change in the drawing. No way has a `data-covered` mark, and the preview shows the sides solid at the exit to Eastern Altepa Desert and at the six passages.
- Not in the ticket or a remark: four large free-standing rocks in the hall's bend now have an outline with bare paper inside (`wall-15` to `wall-18`), near (1363, 1023), (1429, 986), (1454, 1023) and (1387, 1062). Dungeon page, W-08, asks for it since 2026-12-30, also where the game map leaves them out. This settles the doubt about the rocks in the first report. They are 20 to 26 px across and rise 5 to 7 yalms.
- Everything else is as it was. The checks still name door _4t2, which is the giant shell, and 12 drops of up to 1.7 yalms with no line. The drops were not looked at one by one; the tallest are at the edges of mushroom caps.

Unsure:
- The rocks' outlines follow the foot of the steep part in the height map, and may be off by 1 or 2 px.
- Rocks of about 9 px, just under the 10 px of the rule, are left out: (1395, 928), (1421, 1120), (882, 1056).

# Run of 2026-12-31, second one, round 0 (regeneration ticket, cartographer.feedback.json changed)

- Remark hollows-with-water: done. `wall-5` (M-7) and `wall-t3089e` (N-8) have no `data-pit` any more, and compose leaves them unfilled. Both lines are where they were, closed, with no floor inside. The handoff `stream-openings` now asks the decorator for the pond colour (S-03) and takes back the dry pits. This replaces what the runs of 2026-12-27 and earlier today say here about pits.
- Remark pit-meets-wall: still holds. The hall's south wall ends on the south pond's rim at (1716, 1002) and (1740, 1002), with no floor behind.
- Until the decorator fills them, the two ponds show as bare paper in the preview.
- The other five hollows in the brief's table needed no change: four are drawn as pools already, and the water at (1720, 1020) lies in the tunnel mouth behind the hall's south wall, outside the drawn floor.
- Nothing else changed. The checks name door _4t2 (the giant shell) and the same 12 drops of up to 1.7 yalms as before.

Unsure:
- A sloping rock bank runs along the north wall beside the steps in F-9, about (787, 1134) to (822, 1109). The data has a drop of about 2 yalms along it. It has no line, as on the game map; it is about 10 to 18 px wide, so W-05 could ask for a ledge there.
