import json
json.dump([{"id":"F004","reply":"fixed","text":"labels.json has the exit label \"Promyvion - Vahzl\" (link 22, source the brief's table of exits). Its dark brown arrow starts at (704, 912), where the way past the exit has faded out, and points north to y 860. The name stands on the empty paper to the west, x 352 to 678, y 873 to 917, between the grid lines at y 832 and 960 and about 16 px clear of the arrowhead. I looked at the exit in the whole-zone view: an open arch with nothing of this zone beyond, so I took it for an exit people walk out of.","changed":["exit.promyvion-vahzl"]}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='vahzl-exit']
h.append({"id":"vahzl-exit","for":["reviewer"],"applies_to":{"box":[350,858,720,962]},"text":"The exit to Promyvion - Vahzl has its name and arrow at the open end of the stair corridor, not at the brief's spot (770, 1048), which is set by hand and lies behind solid wall. The arrow lies along the vertical grid line at x 704, because that is the middle of the corridor; it reads clearly over it. The game map draws neither the corridor nor the name."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Pso'Xja, map 9/15: decor

This run is for the ticket about the missing name of the exit to Promyvion - Vahzl. There were no remarks.

- F004, fixed: the exit has its name and a dark brown arrow (E-04, E-05). The arrow starts at (704, 912), where the cartographer's new way past the exit has faded out, and points north. The name stands on the empty paper to the west of it.
- It is lettered as an exit, not small and pale as a teleport (N-02): the whole-zone view shows an open arch at the end of the corridor, with nothing of this zone beyond.
- Why it was missing: the last report said that the brief lists no exits. Today's brief has this one in its table, without an id, so no label for it was there from the start.
- Nothing else is changed: stairs, lifts and the two "Elevator" labels are those of 2026-12-27.

Unsure of:
- That people walk out at (704, 960) is read from the shape of the place. The data has no zone line there, and the spot in the list, (770, 1048), is set by hand and lies behind solid wall.
- The arrow lies along the grid line at x 704, the middle of the corridor.

Still so from the last run:
- The west "Elevator" is turned on its side, as a level one does not fit between the corridor and the hall.
- Its leader is drawn in decor.svg, because compose placed the leader of a turned label wrongly. I did not test that again.
- The flights on the south walk are placed by eye from the 3D view, to a few px.
''')
