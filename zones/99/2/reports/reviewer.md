# Review r0, regeneration run, map 99/2

The ticket's change is there: the sides of the ways past all five passages are solid and fade out, also at 99/5 (I-9), which had dashes before. The cartographer's handoff `southeast-way-dashed` is out of date.

New findings:

- **Medium, decorator (H-6):** two one-way arrows lie on each other at the north drop. `drop-north` is this map's own, `one-way-north` came from the original. The small one should stay.
- **Low, compose (I-9, G-7, J-8):** a very faint tone step where the ways past the passages begin.

F003 (low, compose) stays open. It should go together with `drop-north`.

## Routes

- North drop to the ring: H-6, I-6, I-7, H-7, H-8. Clear, but for the two arrows. In 3D the way beyond lies above the wall at the corridor's end.
- Ring to 99/6: G-8, G-7. Clear.
- Ring to 99/3: G-8, F-8, F-9, G-9. Clear.
- Ring to the idol: H-8, I-8. Clear.
- Ring to the side room: H-8, H-9. Clear, by two ways.
- Round the ring: closed at four places (G-8 twice, H-8, H-9). In 3D rock pillars stand there, and the data has their feet out of reach. The original is the same.
- North Passage to 99/1: I-7, I-8, J-8. Clear.
- North Passage to 99/5: I-7, I-8, I-9. Clear.
- Ring to the South Hall and 99/5: G-9, H-9, H-10, I-10, I-9. Clear.

## What I am unsure of

- **The two platforms (H-8, G-9).** `stops.geojson` has a drop of about 13 yalm to 99/1 at the end of each. The hall below shows as a hole, and a hole has no arrow (W-11), so I ask for none. As people can drop only at these two ends, an editor may want arrows all the same. Nobody has tested it in the game.
- **The north drop (H-6).** Read from the 3D shape, not tested in the game. The brief names 99/0 as the map beyond, F002 names 99/4.
- **The ring's pillars.** I looked at three of the four in 3D. For the one at `wall-3` (G-8) I rely on the height map and the reach data.
