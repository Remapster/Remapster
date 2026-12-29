import json
c=[("F001","fixed","The floor now ends at the walls, the island is cut out and the banks are paper, as on the ten other maps. Both gaps are closed, and the four passages to 264/2, 264/4 and 264/5 still line up and are open."),
("F002","fixed","Each bank has one line, joined from corner to corner, as on 264/2 and 264/11. No second line and no loose end is left."),
("F003","fixed","The roots are gone and the way at (1120, 1344) is open, like those at the same doors on 264/3 and 264/9."),
("F004","fixed","Seen beside 264/8, both trees now have the same brown, rounded outline with a dot. They are a little rounder than there, which is fine for one kind of tree."),
("F005","fixed","The three brown lines are gone; the hollow tree is a plain outline as on 264/2 and 264/6."),
("F006","open","Still so: 264/1 has \"Map #1\" under its title and the ten others have nothing. It is for the editors, as no role draws the title.")]
json.dump({"format":"remapster-review-delta/1","summary":"The maps of the zone now fit together. 264/3 has the same kind of floor and walls as the others, the door of roots is open on every map, and the big trees and the hollow tree are drawn in one way. All 15 passages still line up. Only the line \"Map #1\" on 264/1 is left, for the editors.","new":[],"changes":[dict(id=a,status=b,why=w) for a,b,w in c]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, 264 Yorcia Weald [U]

Looked at the four maps that changed (264/2, 264/3, 264/8, 264/11) and again at all 15 passages from both sides. F001 to F005 are fixed. F006, "Map #1" on 264/1 only, is still open and is for the editors. Nothing new.

## Unsure

- **The banks of 264/3**: they are drawn as land nobody walks on, as on the other maps. The cartographer measured slopes of 31 to 40 degrees there, under the 50 degree limit of the walkable data, so people may be able to walk up. Only a test in the game can settle it. If they can, the other maps may need a look too.
- **Doors of roots** (_7b0 to _7b3, on 264/3, 264/8 and 264/9): now open on all three, as doors.md lists them as doors. If they stay shut for a player, they should be drawn on all three.
- **Big trees at the bends**: drawn on 264/2 and 264/8 only. The texture shows like trees on 264/5, 264/7, 264/9 and 264/10. The game map is too faint to say whether they are landmarks.
- **Woods**: dense and wide on 264/1 to 264/3, thin on 264/9 and open to the south-west on 264/4. The game map is blurred there.
- **Eight ways with a door and no second map** (on 264/1, 264/2, 264/4, 264/6, 264/7, 264/10 twice, 264/11): I take them for warps inside the zone; the data given here does not say where they lead.
""")
