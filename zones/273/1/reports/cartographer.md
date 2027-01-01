# Woh Gates, map 273/1

## Run of 2026-12-31, regeneration ticket, r0

- **hall-bridge-shape, done**: each side of the rock bridge in I-7 is now one uneven natural line along the points of the remark. The square corners and the flat shelves at y 887 and y 905 are gone. The bridge is about 12 px wide at its narrowest and open from north to south. The floors follow the new sides, and the two faint covered lines end on them. In the preview it fits the height map, the view from above and the game map's slant.
- **How it is built**: each side is three pieces with shared ends, and keeps its old ids. As one single line, `svgq.py reach` took it for a wall across the hall below. I added four points on or within half a px of the remark's line, where the pieces meet, so that the joins do not show as corners.
- **outer-rakaznar-opening**: done before this run, not changed. The drawing I was given has the sides of the short way solid, not dashed as the last report says; that fits E-02 for a cave, so I left it and corrected the handoff.
- **Handoff**: one-way-hall now says that an unseen wall runs along most of both sides of the bridge.
- Nothing else changed. lint and reach are clean. finish lists the same three doors and three drops of 1.1 yalm as before this run; I did not look into them.

### Unsure

- Whether people can drop into the hall at the outer corners of the bridge, where the unseen wall has short gaps.
- I could not compare with the bridges of 273/2, as that map is not in my folder.

## Run of 2026-12-30, regeneration ticket, r0

- **outer-rakaznar-opening, done**: the wall of the west chamber is open at the carved front in D-8, from (457,1019) to (470,1036). A short way of about 33 px goes on to the south-west and fades out, with dashed sides, as the front and rock lie over it. The rest of the chamber's wall keeps its course. This settles what F009 had left open.
- **Ticket, exit to Outer Ra'Kaznar (#177)**: the opening is there; the name and the arrow are the decorator's. The handoff gives the spot.
- **Ticket, red arrows (#334)**: nothing in the drawing to change.
- Nothing else changed.

### Unsure

- How far the way goes behind the front: the data has no floor there and the game map draws none, so its length is the short piece of E-02.

## Run of 2026-12-30, r1

- **F009, fixed**: the west chamber is closed again on its old course, and the short way behind the opening is gone. The stone gateway is probably the way out, but that is not settled, and the exit's name and arrow stand elsewhere. The handoff asks an editor.
- Nothing else changed.

## Run of 2026-12-30, r0

- **F008, fixed**: a palisade of tied logs shuts the way in the south-east. A built wall line now stands along it. The tunnel behind stays, with paler sides, as nobody can reach it. It ends in solid rock in the 3D view, so it is closed there and no longer fades out.
- **Ticket, exit to Outer Ra'Kaznar (#177)**: r0 opened the west chamber at the gateway on its south-west side; r1 closed it again (F009, see above).
- **Ticket, red arrows (#334)**: nothing in the drawing to change.
- Nothing else changed.

### Unsure

- Whether the gateway at about (463,1028) is the way to Outer Ra'Kaznar. (Settled above.)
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
