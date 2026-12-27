# Cartographer, 107/0 South Gustaberg

## Round r1

- F002, fixed: the lighthouse chamber is open only at its arch. The west wall goes on to it.
- F004, fixed: the ledge at Vomp Hill's north-east ramp ends in a softer bend that tapers. The ramp's gap is as wide as before.
- `brief.md` changed only by listing my own handoff, so nothing else was redrawn.

The rest of this report is from round r0, which had no remarks and no findings, and still holds.

## What I drew

- The outer edge follows the traced wall lines, cut at the five exits. The ways past the exits are floor on `context`; the two Bastok gates are covered.
- The coast comes from the height map, at the edge where the bank falls to the sea. The traced lines there are broken. Where the data has no land, north of y 896 and south-west of about (1291, 1461), I took the coast by eye from the game map.
- Vomp Hill is drawn with its three terraces, each open at its ramps, and the hill south-east of it with one. The game map shows only an outline and arcs.
- The hill at (1350 to 1430, 1028 to 1112) and the knoll at H-8 are closed outlines without floor, as nobody reaches their tops.
- The Fumaroles: pits are marked `data-pit`, and the rocks beside them are plain outlines.
- Morhen Lighthouse: a built outline, open at its arch, with laid floor inside.

## Moved or left out on purpose

- The hills' ledges are simplified by up to 1.6 px (2 yalms), and several traced lines are joined into one.
- The gate openings are 8 px wide; the tunnels are 6 to 7 px in the data. Narrower openings risk being closed by compose.
- The outer edges of the ramps onto the second and the top terrace are my own lines or moved a few px outward, to keep the ramps open.
- Sheds, tree trunks, scenery hills and the straight ends of the terrain are not drawn, nor is the cliff shelf P1.

## Unsure

- Whether the pits hold water. The data flags some; the 3D pictures show dark ground.
- Whether the lighthouse should keep its outline and chamber, or be a landmark only, as on the game map.
- The coast past the data is only as exact as the 512 px game map.
- The last part of both gate tunnels is made up, since the data ends there.
- `svgq finish` still lists loose ends and drops. The loose ends are the ramps and the coast's two open ends. I read the drops I looked at as further steps on slopes that have their line, or as sheds and trees; I did not look at every one.
