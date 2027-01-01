import json, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "out" / "review-delta.json"
d = json.loads(p.read_text())
d["summary"] = ("The round hall, its entrance way, the pale gallery and the pale counter room are closed, joined and in the place "
 "the data gives them, and the reading tables make the hall easy to know. One question is left for the editors: the map shows no way in, "
 "as the data has no exit behind the shut double door in the north-east.")
d["new"] = [{"role": "data", "cell": "J-6/c1", "box": [1251, 655, 1360, 763], "ids": ["wall-t87c54"],
 "severity": "medium", "category": "missing", "title": "The map shows no way in: the double door has no exit in the data",
 "text": "wall-t87c54 runs closed across the double door in the north-east wall of the entrance way, about (1272, 668) to (1349, 745). "
 "In the 3D view this is a large double door with handles, straight ahead at the top of the steps, and the only other door people can walk up to is the single one in "
 "the south-east wall. The brief's table of exits, exits.json and features.geojson are all empty, so the closed line is right by E-01 as the data stands, "
 "and the roles need change nothing now. But a player sees a hall with no way in or out. For the editors: is this door the zone's exit? "
 "If so, right looks like this: the exit with its zone's name is in the data, the wall is open as wide as the door, a short way goes on behind it (E-02), "
 "and it has its name and arrow (E-04, E-05). Also in: J-5, K-6."}]
p.write_text(json.dumps(d, indent=1) + "\n")
(p.parent / "report.md").write_text("""# Review r0 of 284/0, Celennia Memorial Library

All 43 drawn cells were looked at. One finding, for the editors (`data`); none for a role.

## Routes

The data has no exit, passage or named place, so the walk starts on the largest floor, the hall.

- Hall to the entrance way: H-8, I-7, I-6, J-6. Open; the pale lines read as steps, and the 3D view has steps there. Nothing raised.
- Entrance way to the double door: J-6, J-5, K-6. The way ends at a wall with no reason on the map. Raised for `data`: the door looks like the way in, but the data has no exit there.
- Round the hall along the shelves: I-6, H-6, F-7, E-8, F-9, H-10, J-9, J-8. Closed all the way, free floor round all six tables. Nothing raised.
- Hall to the counter room: I-8, J-8, J-7. The wall is closed. Cleared up: the 3D view shows a counter with a window over it, which nobody walks through.
- Hall to the gallery: G-10 and I-6, where the two ladders stand. No way shown. Cleared up: both only lean on the shelves, and the floor data has no way up.

## Checks

- reach, lint, doors, labels, leaders and decor-check are clean. The three islands reach lists are the gallery (two pieces) and the counter room; both are pale (F-03), and the reasons in the handoffs hold.
- drops lists 12 edges of 1.1 yalms: the two long sides of each of the six reading tables. Furniture gets no ledge. The two 6 yalm drops it calls just off a line are the gallery's edge over the entrance way, where the gallery is broken off on purpose.
- There is no game map, so landmarks were compared with the texture and the 3D view only.

## Unsure

- Whether the double door is the zone's exit. The data cannot tell; an editor has to say.
- The gallery lies 6 yalms above the hall but has the same tone, because one step of tone is 15 yalms here. That follows H-01, so it is no finding, but only its paler outer line tells it from the hall's own floor.
- The gallery is left out over the entrance way and the counter room, though the game has it all the way round. It keeps the walked floor clear, so I let it stand.
""")
