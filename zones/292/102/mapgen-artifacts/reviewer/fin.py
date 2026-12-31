import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The arena reads at once: one calm, closed rim with bamboo all round, as in the game, and open grass inside. The only landmark, the mossy rock in the southwest, is hard to recognise and looks like a pond or a side room. Its outline also pokes over the rim by a px or two."
d['new']=[
{"role":"decorator","cell":"C-13/a2","box":[268,1620,384,1740],"ids":["rock-southwest","rock-southwest-fill","rock-southwest-ridge"],"severity":"medium","category":"readability","title":"The mossy rock does not read as a rock",
"text":"rock-southwest is a smooth, nearly round outline about 100 px wide, filled with the paper colour, with one curved stroke inside. It shares its northeast side with the rim, so on the finished map it looks like a pond or a closed side room of the arena. Nothing names it, and it is the only landmark, so a player cannot tell what it is. In the 3D view from 520,1500 (yaw 235) it is a boulder about 2 yalms high with a peaked top, and the texture and height map show an angular outline of about eight sides. Right would be a shape that reads as a boulder at first sight: the same place and size, but with angular corners and two or three straight facet lines from the peak to the edge, in the manner of the stencil rock; or that stencil itself, standing at about 325,1690 just outside the rim, in place of the three shapes. No shading or hatching (L-04). Also in: B-13."},
{"role":"decorator","cell":"C-13/a1","box":[308,1618,346,1634],"ids":["rock-southwest"],"severity":"low","category":"correctness","title":"The north end of the rock's outline pokes over the rim",
"text":"The outline of rock-southwest ends at 340,1628 on the corner of wall-1. Its square end shows above the rim on the floor side, at about 341,1627. From about x 315 on it also runs so flat against the rim that the two lines merge into one thick wedge. W-04 wants a line that meets another to end inside it, with nothing on the far side. Right: let the outline meet the rim at a clear angle and end on its middle line. If the rock becomes the stencil, this is settled with it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 292/102, Reisenjima Henge

The map shows one closed arena with bamboo all round. Two findings for the decorator, both on the mossy rock in the southwest: it does not read as a rock (medium), and its outline pokes over the rim (low).

## Routes

There is no exit, passage or named place, so the walk starts on the arena's floor.

- From the middle (H-8) north to the rim (C-3 to J-3): open floor, closed rim, bamboo behind it. Nothing raised.
- From the middle east to the rim (L-5 to L-12): closed. The bulge at L-9 follows the unseen wall. Nothing raised.
- From the middle south to the rim (D-13 to K-13): closed, along the unseen walls at D-13 and G-13. Nothing raised.
- From the middle west to the rim (A-4 to A-11): closed. Nothing raised.
- From the middle southwest to the rock (B-13, C-13): the way ends at the rim, but the round shape behind it looks like a pond or a side room. Raised.

## Checks

- reach, lint, doors, labels, leaders and decor-check found nothing. The closed rim is meant (handoff rim-closed), and the brief lists no exit.
- No drop beside walked floor lacks a line. The drops listed all lie outside the rim.
- The ground outside the rim is out of reach and is drawn as paper with bamboo, not as floor.
- There is no game map here, so there was none to compare with.

## Unsure

- On the west side the rim stands up to about 2.5 yalms past the edge of the floor data, at the bamboo stems. The pictures show nothing that stops people before it, but nobody has tried it in the game.
- The bamboo on the west (A-5 to A-10) looks thinner than on the other sides, though the game is as dense there. The frame leaves little room, so it is not raised.
- The severity of the rock: it misleads nobody about where to walk, but it is the only landmark and cannot be recognised.
""")
