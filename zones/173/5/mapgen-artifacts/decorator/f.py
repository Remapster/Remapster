import json
p='out/labels.json';d=json.load(open(p))
l=d['labels'][0]; l['label']['text']='Western\nAltepa Desert'; json.dump(d,open(p,'w'),indent=2,sort_keys=True)
json.dump([
{"id":"small-pools","for":["reviewer"],"text":"14 small pools are filled though the game's map does not show them: the pictures and mg view show water in them, and unfilled they read as holes. The game's map shows only the three large ones, two green and the south chamber's in a greyer shade; all 17 are drawn in the one pond colour.","applies_to":{"box":[820,1015,1190,1455]}},
{"id":"clam","for":["reviewer"],"text":"The small circle in the south chamber is a giant clam that stands on the floor, the object that brief.md lists as door _4t3. The game's map does not draw it. It is no door symbol.","applies_to":{"box":[900,1417,918,1434]}},
{"id":"south-end-no-label","for":["reviewer"],"text":"The open south end has no label: neither the brief nor the game's map names an exit there.","applies_to":{"box":[1165,1465,1205,1496]}}
],open('out/handoff.json','w'),indent=2)
open('out/notes.md','w').write("""# Decor notes, map 173/5, round 1

- Water: 17 pools, filled from the drawn shore lines; the three large ones run on to the rock wall. The game's map shows only these three.
- The game's map has no landmarks here and one name, Western Altepa Desert. The label is where it is printed, above the arrow, in the same two lines, at the exit type's own size (a little smaller than printed).
- Added: a small circle for the giant clam in the south chamber (door _4t3 in the brief).
- Left out: shelf fungi, corals and plants along the walls; the game's map does not draw them.

Unsure:
- Whether the 14 small pools should be filled, since the game's map leaves them out.
- Whether the clam is worth a mark.
- Where the open south end leads: no source here names it.
""")
