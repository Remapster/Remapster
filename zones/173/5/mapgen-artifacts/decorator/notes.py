import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='small-pools':
        e['text']="14 small pools are filled though the game map does not show them (S-01 asks for water where the game map shows it): the pictures and mg view show dark pools there, the floor is cut out inside each, and unfilled they would read as holes. They are ponds, no holes or pits (W-11, W-12). The game map shows only the three large ones, two green and the south chamber's in a greyer shade; all 17 have the one pond colour (S-03)."
    if e['id']=='clam':
        e['text']="The small circle in the south chamber is a giant clam that stands on the floor, the object that brief.md lists as door _4t3. The game map does not draw it. It is no door symbol and no pit. It now has the paper colour inside (L-01)."
h.append({"id":"cavern-steps","for":["reviewer","cartographer"],"text":"New: the climb from the cavern (about 1) to the east hall (about 8) is a flight of broad, bent rock steps, seen in the texture and in 3D. The game map does not draw it. There are 8 lines in decor.svg, one per tread edge where the texture shows it, 6 to 11 px apart; compose puts more between them, so the finished map shows more lines than there are steps. The upper lines end short of the walls because rough rock slopes lie on both sides of the flight. The two slopes at the middle junction, near (950, 1015) and (1150, 1020), have no such lines and stay plain, as ramps (F-08).","applies_to":{"box":[1168,1132,1240,1192]}})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Decor report, map 173/5, regeneration, r0

No findings and no feedback for the decorator. Changed for the style guide of today:

- Classes in decor.svg are those of today's tokens.css.
- Stairs (F-08): the flight of rock steps from the cavern up to the east hall is new, 8 lines.
- water.pool-17 follows the shore line the cartographer moved for F002.
- The giant clam in the south chamber has the paper colour inside and the decoration outline.

Checked and left as it was:

- Water: 17 pools in the pond colour, each up to its shore line or the rock wall. They are water, not holes or pits.
- The one name, Western Altepa Desert: where the game map prints it, in two lines, at the exit type's size. Its arrow starts where the drawn way ends.
- The game map has no landmarks here. Clam shells, corals and plants along the walls are left out, as on the game map.

Unsure:

- Whether the 14 small pools should show, since the game map leaves them out.
- Whether the clam is worth a mark.
- Whether the rock steps should be stairs: they are broad and natural, and the game map does not show them. compose draws more lines than there are steps.
- The open south end has no label: it is a passage to another map of the zone, and E-04 (under discussion) says nothing names it.
""")
