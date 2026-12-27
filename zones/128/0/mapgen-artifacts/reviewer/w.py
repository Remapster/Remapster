import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The valley, its two tunnels and both exits to Cape Teriggan stand where the data and the game map have them, and the walls are whole. One question stays: ledge-1 closes the eastern part with a plain line, and nobody knows yet whether players can climb back over it."
d['coverage'].update({
"I-7":"north-east corner of the main valley, the wall follows the cliff foot",
"I-8":"walls right; ledge-1 stands on a real rock face from cliff to cliff and joins both walls, but reads as a closed wall: raised for the editors",
"J-8":"east side of the eastern part, the wall follows the cliff foot and the game map",
"E-8":"west tunnel with dashed sides as in E-08, fades past the exit line, the arrow starts at its end; the drops listed here are the tunnel's own rock sides",
"F-8":"tunnel bends as in the data and on the game map, its mouth into the valley is open",
"F-9":"only the valley's south-west corner, wall whole",
"G-9":"south wall follows the cliff foot, bends as on the game map",
"H-9":"south wall right; the notch at a2 is the short south cave of the data, open to the valley",
"I-9":"south-east tunnel as in the data, both sides dashed; the game map does not draw it",
"J-9":"the mouth of the south-east tunnel is open, solid walls meet the dashed sides",
"I-10":"the tunnel's last bend is as in the data, sides whole, open towards the exit"})
d['new']=[{"role":"data","cell":"I-8/d3","box":[1180,1010,1190,1048],"ids":["ledge-1"],"severity":"medium","category":"readability",
"title":"Can players climb back west over ledge-1?",
"text":"ledge-1 runs from cliff to cliff and looks like any wall, so the eastern part and its exit to Cape Teriggan look closed off from the main valley. The line itself is right as far as the pictures tell: a rock face falls about 3.5 yalms to the east there (2.0 to -1.5 at y 1028), and in 3D it is a rock band across the whole way. The game map does not draw it, and the data counts the face as floor, as it does the cliffs, so it does not settle the question. Somebody has to try it in the game, at the south end (y 1040 to 1046) too. If players can only drop down to the east, the decorator adds the red one-way arrow of E-09 at (1184, 1028), pointing east. If they can walk up, the cartographer opens ledge-1 where they do, or removes it if that is its whole length."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Valley of Sorrows (128/0)

The map is sound: walls, both tunnels, both short caves and both exits agree with the data, and with the game map where it draws them. One finding, for the editors.

## Unsure

- **ledge-1 (I-8/d3).** The rock face is real, about 3.5 yalms high. Whether players can climb back west is not in the data. Until somebody tries it in the game, the eastern part looks closed off on the map.
- **West tunnel (E-8, F-8).** The game map shows it as a pale way with thin solid sides. E-08 gives dashed sides to a covered way "the game map does not show openly". I let the dashes stand: the hill lies over the tunnel (L-05), and both tunnels then look alike.
- **South-east tunnel and its exit (J-9, I-9, I-10).** They are in the data only; the game map has neither. I found no reason to doubt them, but nobody has confirmed them in the game.
""")
