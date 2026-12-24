# Review r0 of map 71/1, The Colosseum

The map shows what the game map shows: the arena, its rim, both corridors, six stands and four fire stands. Shapes and places agree with the data. No way is closed that should be open.

## Unsure, for the editors

- **Exit to Aht Urhgan Whitegate.** The game map prints this name with an arrow at the west corridor. The data has no zone line there, and a shut door closes the corridor in the models. The map has no opening and no label, after T-06. Raised for `data`: is it an exit or not?
- **East corridor.** The game map leaves its end open, without a name. The map closes it, because a shut door stands there in the models and the brief lists no exit. Not raised.
- **Depth of the stands.** They are shallower than on the game map, whose boxes also cover the awnings people walk under. Accepted, as it shows all the floor people walk on.

## Small

- The paper fill of the stands stops about 0.5 px short of their outlines (low, `decorator`).

## Checks

`lint` names four stubs: they are the jambs of the two gates and are meant. `reach` lists seven closed areas as meant: the arena with its corridors, which has no exit, and the six stands. `doors`, `drops`, `labels`, `leaders` and `decor-check` found nothing.
