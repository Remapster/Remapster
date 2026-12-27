# Review r0 of 62/1, Halvung, after the zone review

Seven of the eight open findings are fixed. F001 stays open. Two new findings, both for `compose`: one medium, one low. Nothing is left for the cartographer or the decorator.

## What I am unsure of

- **Height tone.** The exit road to Wajaom Woodlands climbs to 30 yalm without getting lighter, and it did get lighter in the last review. The main floor's height moved from -16 to -10 yalm when the lava left the floor. I cannot see from here why the same height now has different tones in different places.
- **The cauldron.** The drawing of 62/2 is not in this folder, so I could not compare the size of the two.
- **The rocks in the pits** are paper or floor in colour. They are simplified, and nobody walks on them.
- **Exit z1q8** still has an arrow without a name of its own, beside its road, as on the game map. I accept it.

## The checks

- `reach`: all 8 exits and the 6 ways to 62/2 are reachable, no islands left.
- `doors`: the 11 without a line are the hatches of hanging cages, which are furniture.
- `lint`: the 4 stubs are the short walls beside gates.
- `drops`: the tool still lists 411 spots without a line. I did not go through that list again; the walls I looked at in the cells have none missing.
- `labels`, `leaders`, `decor-check`: nothing.
