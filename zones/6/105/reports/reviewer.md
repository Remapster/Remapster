# Review r0 of map 6/105, Bearclaw Pinnacle

No findings. All 35 cells looked at; `svgq.py` reach, lint, doors, labels, leaders and decor-check report nothing.

## Routes

- Exit to Uleguerand Range (F-11) to the crossing (H-8), by G-11, H-11, H-10, H-9: open all the way, walls closed on both sides. Nothing raised.
- Crossing (H-8) to the passage to map 6/0 (M-5), by I-8, J-8, K-8, K-7, K-6, K-5, L-5: open all the way; the sides fade past the passage. It has no name, as passages get none (E-04).
- Crossing (H-8) to the pit (H-5), by H-7 and H-6: a dead end, and the brown pit says why. Cleared up: the floor drops 5 to 6 yalm there, and stops.geojson has an unseen wall along the rim.

## Cleared up

- Rock shelves and inner sides of the bends: profiles of the height map show a rise steeper than 45 degrees at the drawn lines, so bare paper behind them is right.
- Mounds on the outer side of the bends (K-8, H-11, G-11): they climb gently from one end, so plain floor without a line is right.
- The six drops that `measure.py drops` lists: three are in the tunnel past the exit, which is left out; three are rock faces with the wall line at their foot.

## Unsure

- **The pit at H-5.** The floor data counts its bottom as reachable, while the unseen wall says people cannot get in. If people can drop in during the game, it is a hole (data-hole) and not a pit. Only a try in the game settles it; the cartographer's handoff pit-north-end asks the editors.
- **The tunnel past the exit at F-11.** The data has about 360 px more of it. Leaving it out fits a zone line that fills the tunnel, but nobody has tried it in the game.
- **The height tone.** The drawn floor climbs from about 110 yalm at the exit to 134.5 at the passage, and the map shows one even tone. `mg tone` gives a step of 15 yalm, by its own minimum of 120 yalm from lowest to highest, so I raised nothing. If the editors want the climb to show, that minimum is what to change.
