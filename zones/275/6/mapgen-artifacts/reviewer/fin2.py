import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The corridors are now 18 px wide and the round halls full octagons, with doorways that keep the width of the doors. The two roots and the one-way arrow in the great hall are drawn. The map is clean, all doors and passages are open, and nothing is open for the roles."
d['coverage'].update({
"I-9":"the red arrow crosses the ledge from the high floor to the low corner, its head clear of all walls and the door; the short ends at the north-west door are its posts and leave 12 px open. The drops listed beside the ledge are ornaments on the bank",
"J-9":"east wall of the great hall as before; the way out has the door's width, then 18 px",
"I-10":"south wall of the great hall as before, joins",
"J-10":"last hall is a full octagon, doorway open, bend closed"})
d['changes']=[
{"id":"F003","status":"fixed","why":"All corridors are 18 px wide and all eleven round halls are full octagons 54 px across, on the edge of the walkable floor. The doorways are 12 px, and the passages have the width of the corridors. Every joint is closed; svgq.py doors and reach find nothing shut."},
{"id":"F004","status":"fixed","why":"one-way-great-hall crosses the east side of ledge-t651b4 at 1155,1118 and points west. The tail starts on the higher floor, and the head lies in the lower corner with room around it. The small size is right here."},
{"id":"F005","status":"fixed","why":"roots and roots-north stand on the two pits, with paper fill and rm-s-decoration, clear of the walls and doorways. They take in the broken floor round the pits as well. Whether the outline is the one of 275/8 cannot be seen from this folder."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 275/6, after the zone review

F003, F004 and F005 are fixed. No new findings.

## Unsure

- **The outline of the roots (Z-01).** It is the decorator's own, a star of about 22 by 25 px, drawn without sight of 275/2 and 275/8. This folder does not have those maps either. Somebody who sees the zone should compare them.
- **The arrow in the great hall (E-09).** It follows F004. The data of this map shows an open edge, but not that the game lets people drop there.
- **The width of the corridors.** It follows F003 and the walkable floor. In 3D the wall faces stand about 13 px apart, and the outer strip of the floor lies behind them. That is so for the whole zone, and all its maps should be alike.
- **The passages to 275/9 (two) and 275/0.** The game map draws a wall at each; the data has an open arch, and the map follows the data. Whether the event keeps these doors shut is not known.

## Checked and found right

- The eight loose ends that lint lists (wall-89 to wall-96) are the sides of the four passages. compose carries them on and fades them.
""")
