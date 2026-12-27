import json, pathlib
o = pathlib.Path(__file__).resolve().parent.parent / 'out'
p = o / 'review-delta.json'
d = json.loads(p.read_text())
d['summary'] = ("The three faults for the cartographer and the decorator are fixed, and the changes brought no new ones. "
                "The map matches the data and the game map, and every way is open. "
                "Only the square ends of some ruin walls are left, a blemish for compose.")
d['new'] = []
d['changes'] = [
 {"id": "F001", "status": "fixed", "why": "Both rocks have a closed outline at the rock in the texture, wall-29 at y 985 to 1000 and wall-70 at y 1016 to 1031, with the floor taken out and open grass between them."},
 {"id": "F002", "status": "fixed", "why": "tree-32 stands south of wall-18, clear of road, wall and cliff; the road crossing is free."},
 {"id": "F003", "status": "fixed", "why": "hill-13 ends on open ground, clear of wall-28."},
 {"id": "F004", "status": "open", "why": "compose draws them as before: in I-9 wall-17 is still square at both ends and wall-18 at its north end, and in I-10 wall-19 is too."},
]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
(o / 'report.md').write_text("""# Review r1 of 81/0, East Ronfaure [S]

The 21 cells of this review were looked at. F001, F002 and F003 are fixed. F004, low and for compose, stays open. Nothing new.

## Unsure

- **Square wall ends (F004).** I still do not know why compose tapers some free ends and not others. Of its eight walls I saw wall-17, wall-18 and wall-19 again in this review. The others lie in cells that did not change.
- **Cheval River.** The name stands about 330 px east of the river, far from where the game map prints it. The decorator says its place was given in `water-names.json`, which is not in this folder. I raised nothing.
- **Closed valley in the west (G-9, F-9).** The data counts the valley behind the palisade as reached, but nobody found a way past. It stays closed, with pale lines behind.

## Flagged by the tools, and fine

- `doors`: _290 and _291 stand in ways that are open on the map.
- `reach`: the three islands are the south land, its yard and the west valley, all meant.
- `leaders`: the river's leader ends in the water, and crosses the cliff once and a road band that has no lines.
- `lint`: the loose ends are free-standing ruin walls.
""")
