import json
p='out/handoff.json'; h=json.load(open(p)); T=[1246,1022,1380,1184]
new={
"tor-cliff-lines-drawn":(T,["reviewer"],"Remarks tor-cliff-lines and tor-fine-lines: the cliffs are cliff-1 to cliff-6, drawn anew from the edges of this run's floor: one width, 0.5 px, against 3 px for a wall. Where a cliff is about 1.2 px wide or more, a line runs inside it along each edge; where it is narrower, one line runs down its middle and lies up to about 0.2 px over the floor on either side (19 of 11207 square px in all). They are filled shapes in rm-f-ink, not strokes, as the thinnest solid line class that shows here is 1.5 px. The floor's edges stand on quarter px; the lines beside them lie half their own width further in, so their points have two decimals."),
"tor-foot-open":(T,["reviewer"],"No line stands where a ledge touches the ground of the plain, as the cartographer's handoff tor-cliffs-to-draw asks: (1371,1097), (1367,1107), (1257,1139), (1325,1175), (1335,1179). Only the darker ground parts them there. The first two are the ways up tested in the game; I do not know whether people can walk up at the others."),
"tor-bare-chips":(T,["reviewer"],"Finding F006: two slits in the top's floor, at (1349,1047) and (1271,1157), under 1 px wide, get no line and no rock tone. The height map shows a slope there and no clear cliff. They show as faint pale marks at high zoom only."),
"tor-cliff-faces":(T,["reviewer"],"Remark tor-cliff-tone: cliff-faces keeps its pale rock tone, rm-f-rock, cut anew to the new gaps. It stops at the wall lines of the hills and rocks that touch the Tor."),
"ways-darker-fill":([560,780,1520,1325],["reviewer"],"Remark ways-darker: ways-west and ways-east lay rm-f-canopy over the ground of floor-100 and floor-200, up to the wall lines as compose draws them, under half a px into their edge. decor-check lists them on many walls for that. In this run they were made again only round the Tor and round the rock at (638,1025), where the floorplan changed. If the plains' walls or floors change again, they must follow (scratch/wash2.py, after a compose). The height tone of the plains does not show through them."),
"tor-touches-hills":([1276,1050,1380,1184],["cartographer","reviewer"],"In the new floorplan the hole of floor-200 round the Tor reaches the hill at (1373,1055) and the rock at (1283,1179), so no ground is drawn between them and the Tor, and the way round its foot is closed at both. The height map shows a low saddle at each, so this may be right; walkable.geojson has floor there, but marks it as barrier. I drew it as the floorplan has it: rock tone up to the hill's own wall line. Please check whether people can pass."),
"tor-hook":([1258,1022,1268,1030],["cartographer","reviewer"],"At (1262,1025) the hole of floor-200 has a small hook, about 5 px long, off the Tor's north-west corner. It got its cliff line like every other edge and reads as a stray curl from zoom 4 on. If it is no rock, the floor should run on there, and the line goes with it.")}
h=[e for e in h if e['id'] not in new]
h+=[{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,(b,f,t) in new.items()]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 7/0 Attohwa Chasm, r0

No findings were open. One remark was new: tor-fine-lines. The cartographer had also traced the floor of Parradamo Tor anew.

## Changed in this run

- **tor-fine-lines:** done. All cliff lines and rock faces of the Tor are drawn anew along the new floor. The lines have one width, 0.5 px. A narrow cliff has one line down its middle, where two lines ran together into a thick one before. The zigzag from the height map's pixels is gone: 9 % of the pieces of the rock faces' outline are under 0.6 px long; the remark measured about half on the last drawing.
- **The darker ground** follows the new foot of the Tor, and the rock at (638,1025) that the cartographer moved. The rest of it has the same shape as before.

## The other remarks

- **tor-cliff-lines, tor-cliff-tone:** thin lines and the pale rock colour, as before.
- **tor-lowest-ledge, tor-ledges-apart:** no line crosses the lowest ledge where it runs on. Both tested ways up from the ground are open.
- **tor-no-arrows, tor-no-route:** no arrow and no route on the Tor.
- **ways-darker, gas-blocked:** as in the last run. The 16 gas marks are unchanged.
- **miasmas:** nothing is drawn at the 22 places.

The arrow of z074 (`drop-z074`) stays as it was changed on master. The hills, labels and leaders are unchanged.

## Unsure

- **The way round the Tor's foot** is closed in the new floorplan at (1373,1055) and (1283,1179), where a hill and a rock touch the Tor. I could not tell from the heights whether people can pass. It is in the handoff for the cartographer.
- A small hook of rock at (1262,1025) reads as a stray curl. It comes from the floorplan, and is in the handoff too.
- Some ledges still have small corners and notches, such as near (1346,1136) and (1328,1053). I kept them, as they are in the floorplan and the remark tor-cliff-lines asks for no simplifying.
- The ledges also touch the ground without a line at (1257,1139), (1325,1175) and (1335,1179). Only the two ways on the east side are tested in the game.
- I looked at the whole Tor in the preview, but did not trace the way from the ground to the top.
- The gas marks are wider than the gaps and cover the ends of the walls beside them.
- Whether players drop down at the three short lines on the chasm's ledge ways. They have no arrows.
- What exactly Kabhukka's Claws names.
""")
