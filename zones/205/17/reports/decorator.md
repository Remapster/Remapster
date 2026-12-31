# Decorator, 205/17, round r1

No findings were open and there was no feedback for me. The labels and the decor are as the last run left them; only the handoff and this report changed.

## Checked

- **The four new ledges in the east tunnel** (ledge-3 to ledge-6): they touch nothing of mine. They have no red arrow. The data lists one-way drops only at the south-east shelf, and there the height map shows a slope back up beside the ledge.
- **The new pit in the west of the hall** (remark west-hollow-pit, round r0): compose fills it like the other three, and a pit has no arrow.
- **Exit label "Yuhtunga Jungle"**: unchanged, clear of all lines. It stands on two lines as on the game map, a little higher, so that no grid line runs through it. It is the only name on the game map besides the title.
- **Decor**: still nothing to draw. The game map shows no water, buildings or landmarks besides its three pits, and the slopes have no treads.

`svgq.py labels`, `decor-check` and `reach` report no problems. I looked at the preview of the whole way again.

## Unsure

- **South-east shelf in J-10**: the simulated walker finds no way back up, while the height map shows a slope people should be able to walk. I went by the height map; nobody tried it in the game.
- **Lava cracks**: they run through floor and walls alike. The game map leaves them out, and so did I.
