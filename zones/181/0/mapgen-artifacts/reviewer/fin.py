import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A short, straight map that reads at once: exit in the west, two steps, first chamber, four open gates, pillared chamber, and a shut last gate with a paler corridor behind it. Walls, floor, steps and the exit's name agree with the height and texture maps. Only one blemish was found, at the last gate."
d['coverage']['M-7']="The unreached corridor ends in a plain closed wall where the data's floor ends (x 1619), with paler lines and no gap at the corners (F-03, E-01)."
d['new']=[{"role":"compose","cell":"L-7/b2","box":[1504,864,1516,914],"ids":["wall-4","wall-5"],"severity":"low","category":"design",
"title":"Dark wall ends poke past the last gate",
"text":"wall-4 and wall-5 end on the gate line wall-t0ceb8 at x 1508, but in map.svg their dark ends run on to about x 1511, nearly 2 px past the gate's east edge, along the paler wall-6. At zoom 1 this shows as two small dark nubs at the gate's corners. Right: the full-strength lines stop at the east edge of the gate line (about x 1509.5) and the paler lines start there (W-04). In drawing.svg the lines end at the right point, so the cartographer has nothing to change."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 181/0, The Celestial Nexus

One finding, low, for compose: the dark wall ends poke nearly 2 px past the last gate (L-7). lint, reach, doors, labels, leaders, decor-check and drops raise nothing: all 49 drops listed lie away from walked floor, behind the chamber walls or in the tunnel past the exit.

## Routes

- Exit z510 (The Shrine of Ru'Avitau) to the last gate, by F-7, G-7, H-7, I-7, J-7, K-7, L-7: open all the way through doors _510 to _513. The two pale lines in G-7 read as steps. The way ends at the gate line at x 1508. The paler corridor behind it reads as a part nobody reaches.
- The last gate back to exit z510, by the same cells: the way out is clear, with an open end, one arrow and the name beside its tip.
- Behind the last gate, L-7 to M-7: closed on all sides, paler lines. Cleared up: the data has no door, exit or way there, and the 3D view shows a shut gate.

## Unsure

- Whether the gate at x 1508 ever opens in the game. The data has no door there, so the line is right by E-01. The cartographer has asked the editor (handoff last-gate-open).
- The line under the title says "Map #1 - Entrance". It comes from the zone's data, and nothing in this folder can confirm it.
- There is no game map, so landmarks and names could only be checked against the data.
""")
