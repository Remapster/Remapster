# Zone review r0, zone 273 (Woh Gates)

Maps looked at: 273/1 and 273/2, each whole beside the game map, then closer at the crossings, open ends and dead ends.

One low finding, for compose: on 273/1 several drops have no shadow at their foot, and on 273/2 every drop measured has one.

## What I am unsure of

- **How people get from one map to the other.** passages.json is empty and the floors do not touch. 273/2 has two crystals (its dead ends at 1085,797 and 1021,1181) that its drawing calls warps. I found no crystal of that kind on 273/1, and neither map shows where they lead. Signs for warps are not built yet, so this is no finding.
- **The south-east end of 273/1 (about 1343,1735).** It is drawn open and fades out, as the game map has it, but no exit in the data belongs to it and the game map prints no name. I do not know where it leads.
- **The east end of 273/2 (1265,1072).** It is drawn closed, as the game map has it, and the floor in the data ends there too. Nothing shows that it is a passage.
- **The drop at ledge-8 on 273/1 (956,1375), about 10 yalms.** It is the one drop between two bends or halls without a red arrow. A rope hangs beside it in the 3D view, so people may be able to climb it, and then it needs none. I could not tell from the data.
- **The reason for the missing shadows.** In walkable.geojson the floor on one side or both is missing at every drop without a shadow, and there on both sides at the maze drop I tested that has one, but I have not seen how compose works it out.
