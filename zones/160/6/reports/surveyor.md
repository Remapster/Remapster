# Survey of 160/6, Den of Rancor, round r0

One trim, `cave`. The map has one storey, so one version shows it all.

- **Removed:** everything more than 2.5 yalms over the floor, which is the cave ceiling and the upper walls. No other operation was needed.
- **Cover:** passes, 99.6% of the floor visible. "Floor no picture shows" is empty. The hidden rest is thin strips under leaning tunnel walls.
- **Wall lines:** 13 lines with the default settings. `waist_yalm` 0.4 and 0.6 were tried and not kept: 0.6 closes the gap in the south tunnel's north wall but loses that wall's western end, and the numbers of 0.4 were no clear gain. Two wall stretches have no line (handoff `wall-line-gaps`).
- **Cut height:** 2, 2.5, 3 and 3.5 were compared. 3.5 fails the cover, 3 passes narrowly (98.8%), 2 and 2.5 show nearly all; the wall lines hardly differ.
- **Remarks and findings:** none this round.

## Unsure

- **Is the stream bed water?** (handoff `stream-bed`, `dark-pools`) brief.md lists 1526 square yalms of water at -36.5 yalm, but `extract water` reports none, the model has no water surface, and the game map draws plain ground. The exit to Cloister of Tides lies in it. The walkable floor leaves it out, so the cover does not count it in the target; it shows in the trim all the same.
- **How far the east tunnel is drawn.** (handoff `east-exit`) The model goes further than the game map does.
- **Shore line.** The low shore between cave floor and stream bed gets no line in the preview.
