# Zone review r0, zone 79 (Caedarva Mire)

I looked at 79/1 to 79/4 whole beside the game map, and laid the parts of the zone they share side by side. There are six findings: three medium, three low.

## What fits

- `passages.json` lists no passage, and I found none: the isles are joined only through other zones.
- The names of isles and exits are spelled the same on all maps.
- No floor is drawn on two maps.

## What I am unsure of

- **Pale or full coasts (79/3).** S-04 says coast looks like a natural wall also where nobody can walk. F-03 and S-02 say that parts nobody can reach have lines of half opacity. I followed S-04 for large isles and S-02 for islets, as 79/1 does and 79/4 mostly does. The style guide gives no size at which an islet becomes an isle, so the editors may want to settle it. The lists of ids in the two findings on it follow what 79/1 draws; at the middle sizes they are my judgement.
- **East basin of 79/4 (I-7, I-8).** Its floor ends in a straight, open edge at (1158 to 1190, 924) and at (1140 to 1184, 1024), with bare land behind and no exit. The ground goes on there in the data, but the walkable floor stops. E-01 leaves the wall open where the floor ends at the data's edge, so I raised no finding. It can look like a way on, and no other map of the zone has such an edge. I could not tell whether a player can walk farther.
- **The camp on 79/2.** The game map shows neither camp. I raised it because 79/1 marks its own. Taking the tent off 79/1 would make them alike too, but would say less.
- **Two ways that fade out with no name**: west of the camp on 79/1 (about 1329, 1168) and west of the one on 79/2 (about 1092, 1072). `exits.json` has no exit there, and both maps draw them alike, so I left them. I do not know where they lead.
- **Mountains.** The game map is blurred. Two large mountains on 79/2 are clear; two more, at about (979, 974) and (1174, 1339), may be large as well, and I did not ask for them.
