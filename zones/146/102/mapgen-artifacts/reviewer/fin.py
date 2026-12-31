import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The hollow, the canyon and the exit to West Sarutabaruta are right and easy to read. Walls join, the two raised shelves are closed as the data has them, and the way out is open where the data's exit lies. One blemish is left at the big palm."
d['new']=[{"role":"decorator","cell":"G-5/a4","box":[833,635,906,701],"ids":["palm-trunk","palm-big","tuft-6"],"severity":"low","category":"design","title":"The big palm's trunk is an exact circle with the crown across its line",
"text":"palm-trunk is an exact circle of 48 px in the building style, so it looks like a built ring or a well beside the uneven rock lines. The crown of palm-big lies across its top line, and tuft-6 stands right against its east side. Place and size are right: the 3D view shows a trunk about 4 yalm wide there, which people walk round. Right would be a slightly uneven closed outline of the same size and place (W-01 has natural lines round a trunk, M-02 a drawn look), with the palm standing inside it as the tree in the picture of L-03, and a few px of floor between the outline and tuft-6."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 146/102, Balga's Dais

One finding, low: the outline of the big palm's trunk (G-5). All 21 cells were looked at; reach, lint, doors, labels, leaders and decor-check report nothing.

## Routes

- West Sarutabaruta (J-7) to the hollow (F-5), by J-6, J-5, I-5, H-5, G-5: open all the way, nothing across it. Raised: the trunk's outline in G-5.
- Round the hollow, by F-4, E-4, E-5, F-6, G-6: the rim is closed. People can walk round the palm on all sides.
- The shelf in E-5: cleared up. The 3D view shows a steep bank with small trees and a standing rock on top; the floor data leaves out nearly all of it.
- The shelf in J-5: cleared up. The 3D view shows a steep rock face, and the floor data stops at its foot.
- The hollow back to the exit: the way fades out past z422, and the arrow and the name follow it.

## Unsure

- The place of the exit. The surveyor doubts it, the cartographer ends the map there. I agree with the cartographer: the data's exit box lies across the whole canyon (y 871 to 919), and the place of arrival z423 lies just north of it. The 3D view shows the canyon going on to the south, so only a try in the game settles it.
- Whether people can get onto the two shelves was judged from the data and the 3D view, not tried in the game.
- There is no game map here, so no landmark could be compared with one.
""")
