import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and reads like the game map with the caves added: every way, chamber and mouth of the data is there and open, the two chasms and the hollow are pits, the crevasse can be followed. Two blemishes are left: the tallest ice spires have no crystal, and the short passage in the south-west stops without fading. Whether people can cross the ice line in the east field is not proven and stands in the report."
d['coverage'].update({
"J-10":"the way south and the cave mouth to the crystal cave are open, wall by the mouth joined",
"K-10":"the crystal cave has its true shape; the doors check finds no line at _7f4, which is right: its box stands free in the middle of the chamber floor, not in a wall, and the game map shows nothing there",
"J-11":"the east end of the south chasm meets the rock; the small field and its neck to the crystal cave are open; the blind chamber is closed",
"K-11":"the way out is open and fades past the zone line, the arrow starts at its end and points to Woh Gates, clear of all lines"})
d['coverage']['F-11']+="; its short piece past the passage is a low finding"
d['new']=[
{"role":"decorator","cell":"K-7/a4","box":[1292,912,1376,948],"ids":["wall-66","wall-67","wall-68","ice.1","ice.2","ice.3"],"severity":"low","category":"readability","title":"The tallest ice spires have no crystal",
"text":"The three crystals stand at the smaller spires near (1284, 930), (1321, 935) and (1345, 955). The tallest one, with its top near (1359, 915) and about 19 yalms over the field in the height map, and those behind wall-68 and wall-67, show only as bare bent strokes. Beside the crystals these read as small hills or stray pen marks. Right: the same crystal stencil at the tallest spire, with its foot near (1360, 936), and at the spire of wall-68 if there is room, keeping clear of wall-65 and the east wall. If they get too crowded, move ice.3 there rather than add one. The lines wall-66, wall-67 and wall-68 mark real drops and stay. Also in: J-7."},
{"role":"cartographer","cell":"F-11/b4","box":[750,1444,768,1458],"ids":["floor-36"],"severity":"low","category":"design","title":"The way past the passage z7f2 stops short, with no sides and no fade",
"text":"floor-36 is only 14 px long, from x 765 to x 751, and has the paper colour, so nothing of it shows: the dashed sides of the covered way are cut off at full strength at x 766. At the exit z7f0 the sides go on along the floor and fade out. E-02 asks for a short piece of at least 32 px where the game map draws none, with its sides fading at the open end. Right: floor-36 goes on west in the line of the cave to about x 733, as wide as the way, and joins its floor without a seam, so that compose can draw and fade the sides."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 267/0 Kamihr Drifts

The map is in good order. All 35 cells were looked at; two low findings, none that sends the map back.

## Not sure

- **Can people cross the ice line in the east field (wall-65, J-7 and K-7)?** The line closes the field from wall to wall. In 3D there is a row of ice blocks about 1.3 to 2 yalms high on their north side, and the game map draws a line there too, so I let it stand. Against it: the walkable floor of the data runs on over the ice. In the height map there are only cracks about 1 yalm wide between the blocks, and a way over the snow shelf at the east rock. If people walk through in the game, the line needs a gap; if they can only drop down to the north, it needs a red arrow. Somebody should try it in the game.
- **The hollow south of the east field (J-8/c3).** In 3D it looks like broken ice with a floe in a dark pool, and the data flags water at -22.5. The game map shows a filled shape and no water, so the pit stands.
- **The crevasse rim (G-11).** That people can drop in is the roles' reading and not tested. There is no room for a red arrow, so I ask for none.
- **The passage z7f2 (F-11).** The brief gives no other end for it than "inside this zone". The map says nothing of where it leads.

## Flagged by the tools, and fine

- Doors: _7f3 is a gate across an open way; _7f4 stands free in the crystal cave.
- Loose ends: five... see the cells J-7, K-7 and F-8: ice faces that end in the open, and walls that end at the west gate.
- Drops: I went by the pictures of every cell and the tallest of the list, not each of the 523. They lie on snow shelves and slopes at the foot of the rock, which the cartographer draws as rock on purpose, and on the ice spires.
""".replace("Loose ends: five... see the cells J-7, K-7 and F-8:","Loose ends (8, in J-7, K-7 and F-8):"))
