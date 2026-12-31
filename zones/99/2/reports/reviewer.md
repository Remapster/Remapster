# Review r1, regeneration run, map 99/2

No new finding. F004 and F003 are fixed: the north drop has one arrow, `one-way-north`, and the walls beside it are whole. F005 (low, compose) stays open: a very faint tone step where the ways past the passages begin.

The ticket's change is there: the sides of the ways past all five passages are solid and fade out, also at 99/5 (I-9), which had dashes before. The cartographer's handoff `southeast-way-dashed` is out of date.

## For an editor to decide

**The arrows on the two platforms (H-8, G-9).** The decorator added one to each. In r0 I had asked for none, as the openings are drawn as holes and a hole has no arrow (W-11, E-09). I accept the arrows now:

- `stops.geojson` lets people drop, about 13 yalm, only at the two platform ends. Unseen walls stop them along most of the rest of the rim, and I found no other drop there.
- The drop leads to 99/1, and E-09 wants an arrow where a one-way drop leads to another map.
- Without the arrows nobody would see that these ends are the way down.

Read strictly, W-11 still speaks against them. If an editor wants none, `drop-platform-north` and `drop-platform-south` go.

## Routes

- North drop to the ring: H-6, I-6, I-7, H-7, H-8. Clear. In 3D the way beyond lies above the wall at the corridor's end.
- Ring down to 99/1 by the platforms: H-8, and G-9 with H-9. Clear with the new arrows.
- Ring to 99/6: G-8, G-7. Clear.
- Ring to 99/3: G-8, F-8, F-9, G-9. Clear.
- Ring to the idol: H-8, I-8. Clear.
- Ring to the side room: H-8, H-9. Clear, by two ways.
- Round the ring: closed at four places (G-8 twice, H-8, H-9). In 3D rock pillars stand there, and the data has their feet out of reach. The original is the same.
- North Passage to 99/1: I-7, I-8, J-8. Clear.
- North Passage to 99/5: I-7, I-8, I-9. Clear.
- Ring to the South Hall and 99/5: G-9, H-9, H-10, I-10, I-9. Clear.

## What I am unsure of

- **All three drops.** They are read from the data and the 3D shape. Nobody has tested them in the game.
- **The map beyond the north drop (H-6).** The brief names 99/0, F002 names 99/4.
- **The ring's pillars.** I looked at three of the four in 3D. For the one at `wall-3` (G-8) I rely on the height map and the reach data.
