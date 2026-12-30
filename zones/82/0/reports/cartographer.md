# Jugner Forest [S], round r0

The run is for the changes on master: three new remarks, and what came in from the original (104/0). No open findings.

## Remarks
- **palisades-to-the-rock**: done. `wall-61` (J-8), `wall-66` (G-6) and `wall-62` (I-6) run on through the given points to the rock, and `wall-62` to the lake's shore. The south end of `wall-61` now ends on the rock line too; it was 3 px short.
- **southeast-bank-ledge**: the line had already come in from the original as `ledge-300`, with exactly the given points and the class of `ledge-1`. It meets the rock and the river's west shore, so I left it as it is.
- **river-gaps-closed**: done at all four places, banks and floor hole. `wall-11` now holds the old `wall-11`, `wall-13` and `wall-10`; `wall-9` holds the old `wall-9`, `wall-8` and `wall-7`. All other crossings stay open.

## From the original
- Kept: the new ledges (`ledge-301` to `ledge-325`). On an overview of the whole map, the height map and the barriers show the same drops here.
- Removed: `wall-300`, `wall-301` and `wall-302`. They stood in the land behind the palisades at K-7 and J-9, which this map leaves out (E-11). The rest of `wall-301` doubled `wall-36` and `wall-37`, and shut the exit to Vunkerl Inlet [S] at L-6.
- The brief's list "Not carried over": nothing brought over. `floor-1` at K-7 and `floor-2` lie in land that is left out, `floor-10` belonged to a cave exit that is gone here, and `wall-36` already has the line at K-6.

## Checks
- The check of ways calls Batallia Downs [S] and the northern Vunkerl Inlet [S] unreachable, as the remark expects. The other four exits are reachable.
- The check of drops still lists drops beside walked floor with no line. I did not go through them: this round draws only what the remarks and the original's change ask for.

## Unsure
- `wall-66` at G-6 has a platform like the one at `wall-61`, with its ramp on the south-west side. So people probably get over it, from south-west to north-east only. The remark does not say so; the handoff asks the editor.
- Spore Hollow: the game map prints the name between the valley at L-6, which is open, and the land at K-7, which is left out. The data does not say which of the two it names.
