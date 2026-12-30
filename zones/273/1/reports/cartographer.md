# Woh Gates, map 273/1

## Run of 2026-12-30, r0

- **F008, fixed**: a palisade of tied logs shuts the way in the south-east. A built wall line now stands along it. The tunnel behind stays, with paler sides, as nobody can reach it. It ends in solid rock in the 3D view, so it is closed there and no longer fades out.
- **Ticket, exit to Outer Ra'Kaznar (#177)**: the west chamber was drawn closed all round. The 3D view shows a gateway in a built stone front on its south-west side, so the wall is now open there, from (457,1019) to (470,1036), with a short covered way behind. No finding asked for this; the brief wants the wall open at each exit. The name and arrow are the decorator's.
- **Ticket, red arrows (#334)**: nothing in the drawing to change.
- Nothing else changed.

### Unsure

- The opening at the gateway is read from the 3D view and the texture: its width is within a few px. The way behind it is a short piece for show, as neither the data nor the game map has one.
- The game map leaves the south-east tunnel open at its end and gives it the floor colour. An editor may want it that way.
- The brief's marker for the exit, (429,993), lies some 45 px from the gateway.

# Earlier run, 2026-12-27

## r1

- **F001, fixed**: the wall of the small ice cave at the end of the north shaft runs round the pool, and the pool is cut out of the floor.
- **F005, fixed**: the shaft in the south-east holds water. It is no longer marked as a pit; its line is the shore.
- Nothing else changed. The brief only adds the handoffs of r0.

## r0

There were no findings and no feedback. The whole map is drawn: natural walls and floor in seven areas.

- **Walls and floor**: both come from one outline, made of the walkable floor and, where the data's walk does not reach, the ground in the trim's picture taken in by 2.5 px (the usual distance between the two). Small nooks are smoothed away. 97 % of the traced length has a drawn line within 3 px.
- **Middle hall**: a rock bridge crosses it from north to south. The trim cut it away; the 3D view and the game map show it. This goes beyond the handed-on remark hall-ledges.
- **Drops**: a line crosses the tunnel at eight crossings (six in the west maze, two in the north) and at the end chamber in G-11, where the two sides lie about 9 to 10 yalms apart. The game map does not show these.
- **Left out on purpose**: the traced strokes at (1139,662-685), (1025-1044,611-618), (452-470,1011-1037) and (1190-1216,1422-1456), which are rock and no walls of a walkway; the rock ring round the shaft; roots at the two gates.
- **Closed lines opened**: at (1252,1184) and (888,1284), where the way goes on past the exit.

### Unsure

- Whether people can jump down the drops at the middle hall and at the crossings.
- The bridge's width and edges are read from a 3D view, not measured in the height map: within about 1 yalm.
- Whether the south-east way leads anywhere. It has no exit in the data. (Settled above.)

`svgq.py reach` finds every exit reachable. It lists two islands, the west chamber and the end chamber in G-11, as meant: both lie behind drops that work one way.

Open after r1: in the preview compose's ground tone still colours the hole cut for the north pool. No water is there yet, so I could not see whether it would lie over it.
