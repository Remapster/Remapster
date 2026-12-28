# Report: 58/0, cartographer, r0

- **west-flight**: followed.
  - The line across the west end of the stairwell at x 923 is gone, so the way to the Lower Deck is open. `wall-t2e6bb` is now two pieces; the north side of the arm is `wall-t2e6bb.1`.
  - The parapet along y 1626 goes on west to the cabin's wall, dashed. It ends on that wall at x 860.
  - The way past, `floor-4`, goes on 40 px west of the opening, to x 883.
  - The east side was already straight at x 1076, with no east arm.
- **cabin-dashed**: already followed, and still so.
- Everything else is as it was. The ticket's change, `title.json`, is not part of the drawing and was not touched.

## Checks

`svgq finish`: lint, reach and drops are OK. Doors names `_1m6`, a box of 1 x 1 yalm at the tarpaulin over the crates on the bow; nothing is drawn for it. The other seven doors it names are the same in the approved original.

## Unsure

- The parapet is 7 px thick (y 1626 to 1633) and is drawn as one line, on its north face.
- The way past lies on the cabin floor of the same colour, so its fading end hardly shows. The opening is what tells people that the way goes on.
