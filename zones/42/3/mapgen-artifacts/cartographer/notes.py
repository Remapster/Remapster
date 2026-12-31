import json
A=["decorator","reviewer"]
json.dump([
{"id":"north-tunnel-closed","for":A,"text":"Remark north-gate-closed: the north tunnel in I-7 ends at its shut wooden gate, with one straight built wall (wall-9) at y 877. The original goes on north of it; here that floor and its walls are left out on purpose (E-11), though walkable.geojson and the game map still show floor there. Nothing belongs north of y 877: no exit label, name, arrow or decoration.","applies_to":{"box":[1084,812,1144,892]}},
{"id":"south-tunnel-closed","for":A,"text":"The exit at H-9 is gone (row 1 of the brief's table). Its zone line was at y 1158, but the tunnel stays open and walkable beyond it, down to y 1280, where the data ends, and the game map draws it that far. So the wall stands at y 1280 and not at the old zone line. No exit label.","applies_to":{"box":[1004,1130,1070,1286]}},
{"id":"south-tunnel-one-way","for":["decorator","reviewer","editor"],"text":"stops.geojson has an unseen wall across the south tunnel at y 1099, from x 1016 to 1033. It stops only people who come from the hall in the north; from the south they can come through. In 3D nothing stands there and the floor has no step. The way is left open, with no line. Question for the editor: are people in the game really stopped here on the way south? If so, it is a one-way place, which may need its sign (E-09).","applies_to":{"box":[1008,1088,1042,1110]}},
{"id":"original-kept","for":["reviewer"],"text":"Everything else is as in the files this run started from: the free end of ledge-t54909 and the ways to 42/1 and 42/2 with no drawn floor that lint and reach name are in the approved original too. The data-covered=\"no\" on floor-3 (H-8/a4) came from master and stays; it settles the older finding F001.","applies_to":{"box":[955,955,1090,1105]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 42/3, round r0

This map is an alternate of 26/3. This run is for a regeneration ticket, with one new remark and no open findings.

## Remarks

- **north-gate-closed (done):** the north tunnel in I-7 now ends at its gate. One straight built wall (`wall-9`) runs from (1104, 877) to (1124, 877) and meets `wall-3` and `wall-t9c31f` at their ends. The floor north of y 877 and `wall-4`, `wall-5` and `wall-7` are gone. The floor and walls south of the gate are unchanged. In 3D the shut wooden gate with its bar shows from both sides.

## Kept

- The changes from master, with `floor-3` (H-8/a4), are untouched.
- The south tunnel (H-9, gone exit) still ends with a wall at y 1280, the end of the walkable floor.
- `svgq.py finish` is clear. It still names the free end of `ledge-t54909` and four ways to 42/1 and 42/2 with no drawn floor; the approved original has them too.

## Unsure

- **South tunnel, y 1099:** the data has an unseen wall across the tunnel that stops only people coming from the hall. Nothing shows there in 3D. The way is left open, and the handoff asks the editor whether people are stopped there in the game.
- **South tunnel, y 1280:** nothing in the 3D data closes the tunnel at its end. The wall there follows E-01.
""")
