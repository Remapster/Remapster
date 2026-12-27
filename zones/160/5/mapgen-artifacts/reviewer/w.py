import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map shows the tunnel, the gate, the chamber and the south-east tunnel as the data has them, and a player who knows the game map finds the way at once. "
 "Walls join, the exit and the passage are open, and the drop at the south-east tunnel has its ledge and red arrow. One blemish: the arrow's light border pales the ledge beside it.")
d['coverage'].update({
 "G-7":"exit open and fading, arrow starts just past the drawn end and its name is clear; upper side of the gate narrowing joins cleanly. The drops listed north of y 860 lie past the exit, rightly left out",
 "H-8":"chamber outline follows the data; six pillars stand where the height map has them, and the drops listed there are their sides. The ledge at the tunnel mouth is right (about 5 yalms, too steep to climb), but pale beside the red arrow",
 "I-8":"only the bend of the tunnel's east wall in the south-west corner, joined and clean",
 "H-9":"west wall of the south-east tunnel, clean; the arrow's tail lies on the tunnel floor; open at the passage to 160/4",
 "I-9":"east wall of the south-east tunnel, clean, fades out past the passage"})
d['new']=[{"role":"compose","cell":"H-8/d4","box":[1050,1064,1070,1084],"ids":["one-way-ledge","ledge-te72bf"],
 "severity":"low","category":"readability","title":"The red arrow's light border pales the ledge it crosses",
 "text":"The light border of one-way-ledge lies over the lines and lightens them. The south-west third of ledge-te72bf, from about 1053,1080 to 1066,1073, turns grey-brown and looks like a gap beside the wall; the edge of pillar-4 and the top of wall-te72bf.2 are paler too. On the style guide's sheet for E-09 the edge stays dark right up to the arrow. Right would be: the border lightens the floor only, and the lines keep their full ink. Moving the arrow does not help much, as pillar-3, pillar-4 and the tunnel's walls leave it little room."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 160/5 (Den of Rancor)

All 8 cells were looked at. One finding, low, for compose: the light border of the red arrow pales the ledge at the mouth of the south-east tunnel.

Unsure of:

- **The one-way drop.** The height map has a rock face there, from about -6 to -9 yalms down to -13, in 3 to 4 px, so ledge and arrow fit the data. The game map shows no line, and nobody tested in the game whether people can climb back up.
- **The pillars.** The game map does not draw them. The height map and the 3D view show them clearly, so they are kept as the chamber's landmark.
- **The exit arrow.** The left wing of its head just touches the vertical grid line at x 832. E-05 says the head lies on no line; I took that to mean drawn lines, not the grid, and raised no finding.
- **The gate.** The way is drawn much narrower than on the game map. The data has it so, and R-06 asks for the true width.
""")
