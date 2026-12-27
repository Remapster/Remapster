# Review r1, map 44/2 (Abdhaljs Isle-Purgonorgo)

All five findings of the last review are fixed. One new blemish (low) is left: the coast jumps from dark to pale where the sea ends.

What I am unsure of:

- **The strait at the southern beach.** The walkable data still has a gap there. The height map shows ground about 0.4 yalm under the water all the way across, against 6.7 in the bays, so wading is very likely. Nobody has tried it in the game.
- **The added coast in the north.** coast.north-mouth is on neither the game map nor in the data. It is there so that the water keeps its colour at the coast. An editor may prefer the sea to end without it.
- **The isles.** S-02 names islets that only the game map has. These ten are in the data too; I applied the rule because nobody can reach them.
- **The covered ways.** The 17 joints are only about 10 px long, and at normal size they look like pale notches. They follow E-08, so I raised nothing.

What the checks list and I did not raise:

- lint: the four loose ends are where the walls hand over to the added coast pieces.
- drops: I did not go through each of the 219 lines. Those I followed up in the last review were leaning rock along drawn walls, and boulders.
- reach: the whole floor is one piece; the map has no exit.
