# Windurst Woods 241/0, cartographer, round r0

New drawing. There was no feedback and no open finding.

## What is drawn
- Streets, squares and guild yards as laid floor; the farm and the ground under the grove decks as natural floor; the decks on level 1.
- Banks and cliffs are natural walls. Decks, the residential gate, Leviathan's Gate, the canal and the auction terrace are built walls.
- The ways to Windurst Walls, Port Windurst and East Sarutabaruta are in `context`.

## Fixed earlier and kept
- F001: both holes between deck and platform are outlined and cut out.
- F002: the streets have the laid floor colour.
- F003: no straight walls at x 640; both towers are clean ovals and the way through is open.
- F005: the outcrop's outline closes on the bank.
- F006: the inner edge of the bank south of the Manustery is drawn.

## Left out on purpose
- Outlines of all buildings the game map fills with gold (R-06), so also the eight room groups.
- Lines on the hilltops, and the tops of the two earth arches: the ways below are covered ways since round r1.
- The step in the ground under the deck near (1150, 857).
- Porches, tents and furniture.

## Checks
- All four exits can be reached.
- The islands `reach` lists are strips of low ground beside the decks and the small outcrop.
- `doors` finds no line at the 11 building doors, as those outlines are left out. `_opo` is the open end of the deck.
- `drops`: on the street trim I read every drop that no traced line runs along. They are buildings and porches, tents, the fountain, hilltops and banks drawn at their other edge. On the ground trim I read only the tallest.

## Unsure
- The farm rock at (1058, 850): in the data, not on the game map.
- The stables' fence at x 1407: thin, drawn because the game map shows it.
- The gate towers: their west halves come from the game map, not the data.
- Natural floor in the groves: the game map shows that ground only a little darker than the decks.

## Round r1
- F018: the ways under the two earth arches are covered ways, with paper floor and dashed sides. In r0 I followed the surveyor's note; the game map does cover them.
- F016: the way to East Sarutabaruta follows its bend to the north-east; the way to Port Windurst ends at x 610.
- F017: the canal's sides end on the fountain's outer ring, with no line along it. The ring is measured from the texture; the drawn fountain has to match it.
- Nothing else in the drawing changed. Walls that were split got the id of the traced line they run along.
