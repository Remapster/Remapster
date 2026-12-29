import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and true to the data. The great hall now has its ledge round the lower north-west corner, joined to both walls, and the height tone changes right at it. Nothing is open."
d['coverage'].update({
"I-9":"the ledge runs whole round the lower corner, with a soft shadow on the low side and an even tone on the high side; north-west door open. The drops still listed beside it are ornaments on the bank, not edges of the floor",
"J-9":"east wall of the great hall and way out to the last hall as before",
"I-10":"south wall of the great hall as before, joins",
"J-10":"last hall as before, mouth open, walls join"})
d['changes']=[
{"id":"F001","status":"fixed","why":"ledge-t651b4 runs from the north wall at 1155,1082 to 1155,1155 and on to the west wall at 1082,1155. It meets both walls without a gap, and the two short ends and the ornaments are left out."},
{"id":"F002","status":"fixed","why":"The tone now changes along the new ledge in a straight line. The scallops are gone, and no strip of the lower tone lies on the upper side."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 275/6

Both findings are fixed: the ledge in the great hall (F001) and the ragged tone edge beside it (F002). No new findings.

## Unsure

- **A one-way arrow at the new ledge (E-09).** 3D shows an open edge without a railing, so people may be able to drop from the higher floor to the lower corner. The data does not show whether the game allows it. If somebody knows that it does, a red arrow belongs on the ledge, pointing to the lower corner.
- **The passages to 275/9 (two) and 275/0.** The game map draws a wall at each; the data has an open arch, and the map follows the data. Whether the event keeps these doors shut is not known.
""")
