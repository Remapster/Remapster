# North Gustaberg [S], 88/0, round r1

## Round r1

The floorplan now ends at the palisade at J-3, and the two caves at K-6 are gone. Nothing of the decor or the labels lay there, so `decor.svg` and `labels.json` are unchanged. I looked at the new preview of the whole map: the banner still stands free, and the closed walls have plain paper behind them. In `handoff.json` I brought three notes up to date with these closings. There was no open finding and no new remark.

## Round r0

This run takes over the changes of the original, 106/0, and has one remark, banner-bastok. I made two changes in `decor.svg`. `labels.json` is unchanged. There was no open finding.

### The remark

- **banner-bastok:** done. The banner of the Republic of Bastok was already in the files, taken over from the original, but it touched the label Bastok Markets [S], which only this map has there. I moved it from (1472, 1347) to (1520, 1091), L-9 to N-12, in its full size. `svgq.py banner` gives this as the free place nearest to the exit into Bastok, and now reports the banner as OK. Its words lie between two grid lines. The map had no small label with the nation's name to take out.

### Also changed

- **Arrow at K-6:** the original's brown exit arrow beside the cave at (1362, 724) is taken out. That exit is gone in this zone, and since r1 the cave is too (E-11).

## Unsure

- The banner's top is about 90 px higher than the box in the remark and than on the game map. I followed the rule "as near to the exits as it fits". If the game map's place matters more, `svgq.py banner --all` also lists (1536, 1219) as free.
- Zegham Hill stands very close to the ledge east of it, and `labels` still says NOT OK for it. On the preview the letters touch no line, so I left it.
- `decor-check` still says NOT OK for the fort, the house and the gate to Bastok Markets [S], as in the last run. They read well on the preview.
- The brief lists `ledge-1` as not carried over in its drawing order. That is the cartographer's file, and I did not touch it.
- As before: the foot of the gorge can no longer be reached, but no gate or wall closes it off. Its creek, waterfall and bridge planks stay unless the editors want them out.
