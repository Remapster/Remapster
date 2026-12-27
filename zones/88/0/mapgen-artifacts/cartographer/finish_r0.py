import json, pathlib
O = pathlib.Path(__file__).resolve().parent.parent / "out"
F = O/"drawing.svg"; s = F.read_text(encoding="utf-8")
for a, b in (('d="M438,1052 L437,1056 L428,1049 L412,1046"', 'd="M437,1056 L428,1049 L412,1046"'),
             ('d="M438,1052 L443,1049 L453,1049', 'd="M437,1056 L438,1052 L443,1049 L453,1049')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
F.write_text(s, encoding="utf-8")
H = O/"handoff.json"; h = json.loads(H.read_text(encoding="utf-8")); by = {e["id"]: e for e in h}
gate = "The way is shut by {} and ends at this line, as a closed wall. Everything behind it is left out on purpose (E-11, #350), though the texture and the game map still show it: draw nothing there, no floor, trees, landmark, name or arrow."
for i, what, box in (("closed-gate-e7", "a palisade", [560, 736, 628, 848]),
                     ("closed-gate-e11", "a closed stone gate", [532, 1452, 656, 1572]),
                     ("closed-gate-h11", "a closed stone gate", [964, 1332, 1008, 1440])):
    e = by[i]; e.pop("meant", None); e["text"] = gate.format(what); e["applies_to"]["box"] = box
by["closed-gate-e7"]["text"] += " That includes the beastmen's hut at (576, 809)."
by["gorge-stepped-back"]["text"] = ("No path reaches the foot of the gorge in this zone: banks, low bridge, the cave behind the waterfall and the north side tunnel keep the original's shapes, with half as strong lines (F-03). "
    "They stay, although this is an alternate: no gate, wall or palisade shuts them off, they lie open below the cliffs people walk along, and the game map draws the creek. Whether E-11 is meant to take them out too is for the reviewer or the editors to say. "
    "The timber bridge at (720, 976) is reached and stays full.")
w = by["watchtowers"]; a = "Beastmen's huts stand at (1335, 409) and, behind the palisade, at (576, 809)."
assert a in w["text"]; w["text"] = w["text"].replace(a, "A beastmen's hut stands at (1335, 409).")
h.insert(h.index(by["gorge-stepped-back"]) + 1, {"applies_to": {"box": [426, 1046, 446, 1078]}, "for": ["decorator", "reviewer"], "id": "lost-exit-c8",
    "text": "The south side tunnel at C-8 was the way to the original's exit. The exit is gone and nobody can reach the tunnel, so it is taken out whole and the bank is closed where it began (E-11), instead of a line across its far end as F004 proposed. The north tunnel never was an exit: it stays, closed at its end, as part of the gorge."})
H.write_text(json.dumps(h, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(O/"replies.json").write_text(json.dumps([{"id": "F004", "reply": "fixed",
    "text": "The open end is gone, but in another way than proposed: the whole south tunnel is taken out, not closed at its far end. It was the way to the lost exit and nobody can reach it, so by E-11 nothing of it is drawn, no floor, pale lines or dashes. The bank's line now runs on to the wall at (437, 1056), where the tunnel began. The north tunnel was no exit and stays as it was.",
    "changed": ["wall-47", "wall-48", "floor-28", "wall-30"]}], indent=2) + "\n", encoding="utf-8")
(O/"report.md").write_text("""# North Gustaberg [S], map 88/0: cartographer, round r0

The regeneration ticket (#350) and one finding. Only the closed ways are changed.

## Ticket: nothing behind a closing (E-11)

- **E-7**, palisade: the map ends at the line from (571, 845) to (587, 845). The floor and the paler walls north of it are out.
- **E-11**, stone gate: the map ends at the line from (563, 1456) to (585, 1463). The whole way behind it, to the former exit at E-12, is out.
- **H-11**, stone gate: the map ends at the line from (970, 1338) to (969, 1353). The way behind it is out.

The closing lines were there already and did not move. The walls beside them end on them.

## Finding

- **F004**, C-8: fixed, in another way than proposed. The south side tunnel was the way to the lost exit and nobody can reach it, so it is out whole (E-11). The bank's line closes the place where it began.

## Remarks

- **gone-exit-k3**, **gone-exits-k6**: already done in the last run, and unchanged. People can walk into the three caves, so they stay, closed where their ground ends.

## Left as it was, on purpose

- The foot of the gorge, with its banks, low bridge, cave and north tunnel, keeps its paler lines (F-03). Nobody can reach it, but no gate, wall or palisade shuts it off.
- The loose ends of the ramp at F-9, the door at F-7, the drops and the small island at J-7, which the final checks list, have nothing to do with the closings.

## Unsure

- Whether the editors count the gorge as land behind a closing, because its exit at C-8 is lost. Then its banks, low bridge, cave and north tunnel would go too, and the creek would stay.
""", encoding="utf-8")
