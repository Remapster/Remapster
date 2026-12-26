# Review r0 of 166/0, Ranguemont Pass

All 37 cells were looked at. The map matches the game map, and every way is open. Three findings: one medium for the cartographer, two low for compose.

## Unsure

- **Severity of the East Ronfaure exit**: the way stops about 20 px short of the floor in the data, before its turn south. Nobody gets lost by it, but E-02 is plain about how far to draw. I made it medium.
- **Tone of high ground**: I cannot tell from the style guide or the role guides whether compose keeps natural ground from getting lighter on purpose.
- **Red arrow in the narrow tunnel**: the style guide keeps a stencil in its own size, and this one is wider than the way. The editors may want a smaller one for such places.
- **Dark sheets**: the data flags them as water. The game map shows plain ground, so I agree with drawing none. The editors may decide otherwise.
- **Hole in the north-west chamber**: drawn as a hole by the height map (6 to 9 yalm deep). The game map does not show it, and I do not know if people can drop in.
- **Covered way north of that chamber**: the game map does not draw it. The texture shows the tunnel, and a rock face hides its mouth in the 3D view, so E-08 fits.

## Checks

- `doors` lists five doors without a line: _4m6 lies past the cut of the map, and _4m2 to _4m5 are points of 0.1 yalm inside the east hall. None is a fault.
- `drops` lists 25 drops without a line. I followed up the tallest ones: a rock face at the covered way's mouth, rims of the shallow dips, and the foot of walls. I did not check each of the small ones.
