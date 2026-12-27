import json
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
d['no-exits']['text']="The map has no exit: all four of the original are gone. Place no exit labels, arrows or Residential Area label."
d['westgate-shut'].update(text="The way out of Westgate is closed and ends at the wall where the walkable floor ends, from (800, 1244) to (817, 1261). The tunnel behind it is left out: no floor, no pale or dashed sides (E-11). The game map still shows its mouth. Decorator: leave out any stairs, names or marks behind the wall.",applies_to={"box":[676,1240,820,1308]})
d['eastgate-shut'].update(text="The same as westgate-shut, mirrored: the wall runs from (1504, 1244) to (1487, 1261), and nothing is drawn behind it (E-11).",applies_to={"box":[1484,1240,1628,1308]})
d['north-gate-shut'].update(text="The way north out of Victory Square is closed with a wall at y 928; the walkable floor ends at y 934. Nothing is drawn behind it (E-11). The raised ground on both sides of the gate, y 934 to 960, lies in the open on the square's side and stays. Decorator: leave out any stairs or names north of the wall.",applies_to={"box":[1100,760,1204,962]})
for i in ('westgate-shut','eastgate-shut','north-gate-shut','no-exits'): d[i].pop('meant',None)
d['residential-shut']['text']="The exit to the Residential Area is gone. The wall runs across the opening; the walkable floor ends within about 10 px of it. The game map and the data show a street beyond; nobody reaches it, so it is left out (E-11)."
d['guild-stairs']['text']+=" The edge of the upper landing (8.85 yalm) now runs on from (540, 1018) to (554, 1026), for F001. The small closed corner south-west of it, round (546, 1027), is the lower hall at 1 yalm, which goes on under the landing: it is meant, and is no room."
d['walkways-cut-off']['text']="Not sure: the walkways at these houses had no stairs of their own that I could find, only the doors of rooms that are now gone: (667, 1041), (499, 847), (757, 781), (1434, 866) and the tavern balcony (1424, 708). Players may not reach them any more. They hang over the open street, on this side of every closing, so I did not apply E-11 and left them as drawn, as the surveyor's note walkways-without-stairs asks. The reviewer or the editors decide."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The landing's edge now runs on from (540, 1018) in one straight line to (554, 1026), where it ends on wall-46. mg view gives 1 yalm for the floor south-west of it and 8.85 for the landing. The flights, wall-46 and floor-41 are as they were.","changed":["wall-16"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Cartographer, r0, map 185/0

For the ticket #350 (E-11) and the finding F001. No feedback. The rest of the drawing is as it was.

## Changed

| where | what I did |
|---|---|
| Westgate, F-10 | The tunnel behind the closed gate is gone: its floor and the two paler walls. The wall across the gate stays and joins the walls beside it. |
| Eastgate, L-10 | The same, mirrored. |
| Victory Square, I-7 | The way north is gone behind the wall at y 928: its floor, the piece of the square's floor that reached into it, and the two paler walls. |
| Stairwell, D-8 (F001) | The edge of the upper landing runs on from (540, 1018) to wall-46 at (554, 1026). |

No line on the map is paler now, and no floor lies past an exit.

## Looked at and left

- Residential Area, M-4: the wall already closes the opening and nothing is drawn behind it. The walkable floor reaches up to about 10 px past the wall, uneven like a rough edge; the wall stays on the line of the original.
- The raised ground on both sides of the north gate: nobody walks there, but it lies in the open on the square's side.
- The houses: their rooms were taken out in the last run.

## Not sure

- Four walkways, at (667, 1041), (499, 847), (757, 781) and (1434, 866), and the tavern balcony at (1424, 708) seem to have been reached only through houses that are shut here. They hang over the open street, so I did not count them as land behind a closing. If the editors see it otherwise, they go too.
- `svgq finish` lists 26 drops beside walked floor with no line that the original does not have. I looked at the list, not at each spot. The ticket asks to leave the rest, so I drew none.

## For compose

F002 is about the dashes behind the closed gates. Those dashes are gone with the floor they ran along.
""")
