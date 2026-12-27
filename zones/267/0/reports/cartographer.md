# Kamihr Drifts, map 267/0: cartographer, round r0

There was no feedback and there were no findings.

## What I drew

- **Snow fields**: natural walls and field floor. The walls follow the traced lines, moved to the edge of the walkable floor and simplified.
- **Edges with no traced line** (about 1000 of 17700 px): I found them by script and checked them in the pictures of the whole map, not one by one. They stand at rock and have a wall.
- **Caves**: the 23 caves, with their chambers, are covered ways with dashed sides. The game map leaves them out.
- **Chasms**: the west chasm, the south chasm and the hollow south of the east field are pits.
- **Crevasse**: lower floor with a ledge all round. Its way on under the field is dashed.
- **East field**: a ledge along the low ice wall, and the faces of the tallest ice spires.
- **Exits**: the way to Woh Gates and the south-west passage go on in `context`.

## Moved or left out on purpose

- Snow shelves over 2 yalms high at the foot of the rock are outside the walls, as on the game map.
- Narrow ways are 1 to 3 px wider than the data, so that they stay open.
- The snow bank over the crevasse's cave near (945, 1360) is left out, and the cave's north side moved up to 3 px.
- The square ends of the ground round the east field, and the loose pieces of cliff far from the floor, are left out.

## Checks

- `reach`: both exits are reachable, no islands.
- `lint`: 8 loose ends. Six are ends of the ice faces, two are the open west gate.
- `doors`: two to look at. `_7f3` lies across an open field and `_7f4` stands free in a cave chamber; the way is open at both.
- `drops`: about 520 beside walked floor with no line, up to 4.2 yalms. I read the 40 tallest: ice spires, snow shelves behind the walls and small nooks. I did not go through the rest.

## Unsure

- Whether the ice wall can be climbed from the north. The data joins the floor over it, the heights show a step of 1 to 3 yalms.
- Whether the hollow south of the east field is a pool or a dry pit.
- The west gate: it has a marker for zone 274, but the brief has no exit there. I left it open.
- The cave in the far west, at (720, 1404): its floor is cut off straight and no exit is named. I left it open.
