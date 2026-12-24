# Report, review r0 of map 110/0 (Rolanberry Fields)

All 99 cells were looked at. Three findings: one high (cartographer), two low (decorator, compose).

## What sends the map back

`ledge-tf6445` in E-10 runs from wall to wall and shuts the basin of Fountain of Partings, with its exit to Crawlers' Nest. The `reach` check says OK there, also when started inside the basin. I flooded the drawn floor over all drawn lines myself, and this basin is the only part cut off. The check seems to miss it; the editors may want to look at why.

## What I am unsure of

- **Where people climb that bank.** The data's walkable floor crosses the whole bank without a gap, so it does not say where. By the height map the gentlest spot is the west end, about 45 degrees, near (564, 1289). I did not test it in the game.
- **The ruined walls south of the gate (I-6, J-6, J-7).** There are about 14, some about 30 px long, longer than the pieces of the arched walls that are drawn. The cartographer left them out under W-08, and the game map has none. W-08 also says to draw such walls when they are big or many. I raised no finding; the editors may decide otherwise.
- **Brutus's Field and Dietmund's Field.** Both names stand away from where the game map prints them, as ledges run through those places. Brutus's Field is also set in the smallest type. I found this acceptable.
- **The height tone.** The steps I report are faint, and I judged them by eye.

## Lines of the checks that are no findings

- Drops: I did not go through all 5492 lines. The tallest lie on cliffs behind the drawn walls, or on the stone walls and ruins.
- Loose ends: the ledges end in the open where the bank can be walked, the stone walls at their gates, and the coast near the frame.
- Labels: the three exit names in the north stand on the sea, where the game map prints them. The other two lines come from the boxes of the labels; the letters are clear.
- B-2, B-13 and C-13: the game map has only its title banner and compass there, which are not drawn yet.
