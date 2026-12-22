# Decorator notes, map 230 (Southern San d'Oria), round 1

## What I drew
- Decorations: the two lawn beds in Victory Square (lawn.victory-w, lawn.victory-e) and the courtyard lawn in the Watchdog block (lawn.watchdog), traced by eye from texture L0. All are rm-f-vegetation.
- Landmarks: the four small diamond plinths on the diagonal streets either side of Victory Square (landmark-1..4) and the two square plinths south of the lawns (plinth.victory-w/e). These are the small gold shapes on the game map, and they sit on "floor nobody walks" pieces.
- No water: this map has none in the game map.
- I added no fill for the Lion Square monument: the floorplan already draws its diamond.

## Labels
Every name the game map prints is in out/labels.json, taken from the game map (notes say so). Three are moved away from the game map's spot to keep them clear of walls or grid lines: Lion Square goes just east of the square's wall, Squire Alley a little higher, and Westgate/Eastgate go inside the gate halls one size smaller (region). The Northern San d'Oria exit label moves up to y 602-703 so it stays inside one grid row and clear of the shop leaders. Helbort's and Rosel's leaders now run level, then down to the right of it.

## Owner notes
- auction-label-side: done as written (see handoff auction-no-block). The text is "South / Auction House" on two lines, as on the game map.
- no-auction-block: done. No block is drawn there.
- raimbroy-on-room-333: the label has room 333 and its anchor is inside the room's outline (712,950). Its leader crosses three lines on the way (see handoff raimbroy-leader-crossings).

## What I am unsure of
- The Raimbroy leader breaks the one-crossing rule. The alternative is to move the text far from where the game map has it.
- The Chocobo Stables are left without a fill, though the game map shades them.
- The lawn shapes are traced by eye. The game map draws the Victory Square beds a bit larger, with their steps included.

## Round 2
- The drawing changes (small wall stubs removed) touch nothing of mine.
- F004: I moved Watchdog Alley east, clear of house 343's outline.
- F031: I cut the Watchdog lawn's north-east corner back so the Raimbroy leader passes clear of it. The leader and its text are unchanged.
- Still unsure: the Raimbroy leader crosses three lines, and the Chocobo Stables have no fill.
