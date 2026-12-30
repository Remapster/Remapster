import json
p='out/handoff.json'; d=[e for e in json.load(open(p)) if e['id']!='no-names']
for e in d:
    if e['id']=='west-square': e['text']+=" The arrow of the exit to Outer Ra'Kaznar runs through the square on purpose; it starts at the end of the corridor and ends inside the square."
d.append({"id":"exit-label","for":["reviewer"],"applies_to":{"box":[776,846,1106,938]},"text":"Outer Ra'Kaznar is the only label (E-04, asked for by the ticket). The data has no zone line there, so exits.json is empty and the label exit.outer-rakaznar is added by hand from the brief's list of exits. It stands left of the thin square, on two lines: one line would run into the room at (724, 888). The game map prints no name but the title. The platforms with a funnel are listed as teleporters to map 276/2, so they get neither a name nor an Elevator label."})
d.append({"id":"four-gates-unnamed","for":["reviewer"],"applies_to":{"box":[376,220,1712,1556]},"text":"To decide: the brief also lists Moh Gates (919, 254), Woh Gates (471, 960), Sih Gates (1689, 771) and Dho Gates (1108, 1535), each marked 'people only leave here; Teleport to', set by hand. They have no label. The ticket names only the way to Outer Ra'Kaznar, and E-04 speaks of a door, gate or boat, not of a teleporter. All four points lie on the floor of an end chamber. If E-04 is meant for teleporters too, these four names are missing."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, 276/1 Ra'Kaznar Inner Court, round r0

There were no remarks and no findings for the decorator. The regeneration ticket asked for a name at the open west way (I-7).

- **New label:** Outer Ra'Kaznar, with its arrow, at the end of the west way (E-04). The text comes from the brief's list of exits. It stands left of the thin square, on two lines, because one line runs into the room at F-7. The label check is clean.
- **Decor:** `decor.svg` is unchanged. The thin square (`west-square`) stays, and the arrow lies inside it.
- **Handoff:** the entry that said the map has no names is replaced.
- **Not checked again:** stairs, water and the other landmarks. The results of the earlier runs stand: none but the square.

## Unsure

- Moh Gates, Woh Gates, Sih Gates and Dho Gates are in the list of exits too, as teleporters in four end chambers. They have no label, as the ticket does not name them and E-04 speaks of doors, gates and boats. The reviewer is asked to decide.
- The place of the exit to Outer Ra'Kaznar is set by hand and not exact. The arrow starts where the drawn way ends.
- The west square has the game map's size; the shaft in the 3D data is about twice as wide.
""")
