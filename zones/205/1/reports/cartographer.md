# Ifrit's Cauldron, map 205/1, round r1 of the regeneration run

## This round (r1)

- F004: done. The four rock shelves in the west chamber have ledges along their drops, ledge-9 to ledge-13. They end on the wall or free where the height map shows a smooth slope up. The walls and the floor's shape stay as they were.
- Two narrow stepped banks there have no line, west at y 1121 to 1136 and east at y 1040 to 1062: their steps are about 2 yalm or less and about 10 px wide or less (W-05).
- The brief changed only by the note on tunnel-drop-h7 handed on.

## Round r0

- tunnel-drop-h7: done. A ledge (ledge-8, rm-s-wall) crosses the tunnel at H-7 along the line the remark gives: 985,880 to 983,888 to 984,896 to 986,906. The north wall and the floor's edge got a point at 985,880, about 1 px off the old line, so that the ledge ends on the wall. The south end is the wall's own corner. The floor stays one shape.
- The handoff asks the decorator for the red arrow there, pointing east.
- Nothing else in the drawing changed in r0. There were no open findings.

## What the drawing holds

- One floor of natural ground: the tunnels, the first chamber, the H-7 chamber and the west chamber, with natural walls.
- Short ways past the exit to Yhoator Jungle and past both passages to 205/2.
- Nine pits, at G-6, I-6, G-7, H-7, H-10, J-8, I-9, J-9 and K-8.
- The closed tunnel at G-10, with paler lines.

## Left out on purpose

- The base plates and strips of rock outside the tunnels, and the shelves in the rock wall.
- Lines at the cracks and the small hollows in the first and west chambers. The shelves of the west chamber do have lines now.
- The tunnel behind the exit, beyond 36 px.
- The level 1 pieces of the brief: rock slopes, no bridges.

## Checks

- I looked at the preview of the whole map, and closely at H-7.
- `lint` names five free ends, all of the ledges in the west chamber, and all meant. `reach` names only the closed tunnel at G-10, which is meant.
- `doors` names _5p0, whose box is wider than the tunnel, and _5p4, which lies outside this map. Both are as before.
- `drops` still lists 11 drops with no line, at the cracks, the small hollows and the rock slopes.
- The large drops in `stops.geojson` all come from rock tops that nobody is known to reach. Its unseen walls lie along the pits, most of them stopping people both ways. That supports drawing them as pits.

## Unsure

- West chamber: the gap between ledge-10 and ledge-11 is a slope close to the limit of 50 degrees, so people may not get up there. The other slopes are gentler. Nobody has tried them in the game.
- H-7: the height map agrees with the fall of about 2 yalm (a lip at about 1.4 to 1.7, the chamber at about -0.6 to -1.0). In the north the edge in the pictures bends east, to about 992,882, while the line meets the wall at 985,880. I kept to the remark.
- `stops.geojson` does not list the drop at H-7, so it may miss others like it. The crack in the first chamber (F-6) is about 1.9 yalm deep, and hollows in the west chamber are 1.3 to 2.4. They have no line, as on the game map. A trial in the game would settle whether people get stuck there.
- The closed tunnel at G-10: F-03 has it drawn, the game map leaves it out.
