import json
c=[("F001","fixed","Eleven natural ledges now stand at the wide bays, each from the wall and open at the other end. They have the form of the three on 196/17, and the narrow strips are left out on both maps."),
("F002","fixed","The north wall, the two pieces at y 928 and the south-east corner are built and straight, as on 196/1; the walls beside the low ground are still natural."),
("F003","fixed","The land's colour shows between the dashes of all three covered ways, as on 196/1."),
("F004","fixed","All three tunnels come in to 6 px at y 1128 and widen again, the same neck as on 196/16."),
("F005","fixed","Floor and walls fade out before the cavern's wall. The passage is still open and lies where 196/17 has it."),
("F006","fixed","The three covered ways are 12 px wide, at x 948-960, 986-998 and 1024-1036, the same as on 196/15."),
("F007","fixed","Both pools have one bowed shore from wall to wall with the water up to it, as on 196/15."),
("F008","open","196/14 has not changed: the tunnel still has the colour of laid floor there and of natural ground on 196/15. It is for compose, so the editors decide.")]
json.dump({"format":"remapster-review-delta/1","summary":"The seven findings on 196/1 and 196/15 are fixed: the twin halls, the terraces, the pools and the passages now look as if one hand drew them, and every passage is still open and in place on both maps. Only the colour of the tunnel on 196/14 is left, a low one for compose.","new":[],"changes":[dict(id=i,status=s,why=w) for i,s,w in c]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, 196 Gusgen Mines

Seven of the eight findings are fixed. Nothing new. One low finding stays open: F008, the colour of the tunnel on 196/14, which is for compose.

What I am unsure of:

- **Terraces (F001).** 196/15 and 196/17 now agree, but the walkable floor runs on over the step on both. If people can climb it in the game, the ledges should go from both maps.
- **Plank platforms (F002).** Both halls now have straight walls beside the planks, by W-01 and the game map. The walls themselves are uneven rock, so an editor may prefer the uneven line, then on both maps.
- **The tunnel on 196/14 (F008).** F-01 (colour by the ground) and E-02 (no seam) pull in different directions. That is for the editors.
- **The two holes** (196/15 to 196/16, 196/16 to 196/17) I matched by position and height only, not in the game.
""")
