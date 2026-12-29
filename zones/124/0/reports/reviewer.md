# Review r0, Yhoator Jungle (124/0)

The map follows the data well; no way is blocked. All 42 cells were looked at. Five findings: two medium, three low.

Unsure of:

- **Shafts at the dead ends.** The cartographer left them out because each hole is only 4 to 6 px wide. The style guide asks for a hole however small (W-08, W-11, W-12), so I raised it as medium. The data has a flat bottom at -17 yalms, which it flags as water, and no floor. If the editors take that for water, the mark is water and not a pit.
- **Shafts inside the two caves.** The caves have dark holes of the same kind, at about (1138, 1078), (1158, 1101), (1390, 1386) and (1318, 1389). They lie in covered ways under the clearings, and the style guide does not say whether a pit shows there. I did not raise them.
- **One arrow for two roads.** The finding is for compose, as the decorator says a second arrow in `labels.json` is not drawn. I judged by the picture of E-05 and by the game map, and did not test compose.
- **The west wing** of the south-eastern temple, ending at (1235, 1509), looks like a road out, but the data has no exit there. I accept it as closed.
- `measure.py drops` lists 2379 places. I looked at the tallest ones only; those are bank edges beside drawn walls. The four loose ends of lint are ledges that end where the ground slopes up, as the handoff says.
