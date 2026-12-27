# Survey of 177/2, Ve'Lugannon Palace, r0

**The cover does not pass: 90.4% of the target, 89.6% of all floor; 98% is asked.** One cause accounts for it, and no trim can mend it: see "The hall".

## The trim

One trim, `palace`: no walkway lies over another.

- `cut` above 1.5 yalm: ceilings, gate lintels, and wall ledges that hid the sides of the corridors. With a cut at 3, 5.9% of the target was hidden; with 1.5 (and the ledges out of the count), 0.4%.
- `notfloor` for the ledges and lintels of the lower ring, 3 yalm and more over its floor. It takes 260.6 map units squared out of the count. Spot checks at 13 points found only ledges taken, and the floor at -16 still counted.

## The hall

The hall at (256, 224) has walkable floor in the data at -16.1, but the game's geometry has no drawn surface there, in this map or in the whole zone. Untrimmed one sees its ceiling, trimmed an empty patch of 335.3 map units squared, 9.1% of the target. Without that patch about 99% of the target shows.

I did not mark it `notfloor` or exclude it to make the cover pass: people walk there and the game map draws it. The tool leaves floor out of the shares only where nothing is drawn over it untrimmed; here the ceiling is, so the patch counts as missing. Whoever runs mapgen has to accept this or change that rule.

## Remarks and findings

None in this round.

## Unsure of

- Why the hall has no drawn floor. It may be drawn by the game in another way; the data here does not say.
- After the `notfloor` the cover counts 190.3 map units squared of visible floor as unreached, where it was 0 before. I think these are the low ledges at -13.5 cut off from those above, but I did not trace each piece.
- About 30 map units squared of ledges along the ramp still count as floor in no trim's target.
- The wall lines at the hall and on the ramp's bends need work by hand (`hall-wall-lines`, `ramp-cross-strokes`).

## r1

The round came back because the cover failed (0.904 of the target, 0.896 of all floor). `trim.json` is unchanged.

- **98% cannot be reached with this data.** The hall's 335.3 map units squared have no drawn surface, so a trim that showed everything else would still stop at 90.9%, of the target and of all floor.
- `extract bare` lists nothing for this map: it leaves out only floor with nothing drawn over it untrimmed, and the hall has its ceiling (`be_room01`, at -7). Keeping the ceiling does not help either: the floor would then count as hidden.
- The only edits that would make the cover pass are `notfloor` or `exclude` on the hall. That would call real floor no floor, against the surveyor's rules, so I did not do it.
- To go on, somebody outside this role has to decide: accept the failed cover for this map, or let the cover treat floor as bare when only a ceiling is drawn over it and no surface lies at the floor.

## r2

Sent back for the same failed cover, with no new input, finding or feedback. I ran the cover again: same figures, same cause. `trim.json` is unchanged; what r1 says still holds, and the decision named there is still open.
