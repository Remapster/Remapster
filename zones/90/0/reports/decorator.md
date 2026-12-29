# Pashhow Marshlands [S], 90/0, round r0: decorator

There were no remarks and no findings. The map is an alternate of 109/0, so only the listed changes and the exits were touched.

## Changed
- Outpost (K-6): the fill of the old guard house and the label Outpost with its leader are gone. The new broad tower has a paper fill and an outline.
- Four gates drawn as landmarks, open at their doors: K-4, F-11, I-11, L-11.
- North area (H-4, H-5): its road is drawn from the texture, and two boulders mark door _2i4.
- F-5: the new hut on the way to Hoaxmarsh is drawn.
- Exits: the arrows start at the ends of the drawn roads. The two Grauberg [S] names stand side by side; Rolanberry Fields [S] starts where the game map prints it; Beadeaux [S] is clear of the grid line.
- The ponds, the older roads and the five marsh names are as in the original.

## Unsure
- Outpost: the name is taken out because the house is gone and this game map does not print it. An editor may want it for the new tower.
- Boulders: I did not see them in the views; the mark rests on the cartographer's handoff.
- Gates and hut are not on the game map. They are drawn because they are new here and help people find the way.
- Whether people can enter the hut was not checked.

## Checks
- `svgq.py labels`: all 9 labels clear.
- `svgq.py decor-check` names the gates, the hut and the tower, because they lie on walls. That is meant.
