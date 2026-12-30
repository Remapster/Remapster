# Windurst Woods 241/0, cartographer

## This run (regeneration ticket, 2026-12-30), round r0
- road-walls-open: done. floor-5, the road to Windurst Walls, has data-covered="no". Its sides are solid and go on from the banks south of it. Its shape is unchanged.
- road-port-open: done. floor-6, the road to Port Windurst, has data-covered="no". Its sides are solid and go on from the banks east of it. Its shape and its end at x 610 are unchanged.
- In the preview both roads were already solid before I set the marks: compose now judges them open by itself. The marks keep it so.
- The way to East Sarutabaruta stays dashed: the texture shows a roofed tunnel there.
- Nothing else in the drawing changed, so F001, F002, F003, F005 and F006 stay as they were.
- Every unseen wall in stops.geojson has a drawn line within about 3 yalm. The drops without one that I listed are mostly hilltops, the lake's shore and buildings; I did not look at each one up close.
- `finish` still lists loose ends, doors and drops. The drawing's lines are the same as in the last run; I did not go through these lists again one by one.

### Round r1
- F021: the bank south of the Manustery, the ridge at its north-east end and the small outcrop west of it are no longer street floor. They show bare paper inside their old lines. A shelf about 2 yalm wide between the building and the ridge went with them: it is level with the ground round the building, but shut in on all sides.
- F022: the west and north bank of the farm field and the rock in it have paler lines, as nobody seems to get in.
- Unsure: whether people can walk down the ramp at (1088,755) into the farm field. Ropes hang across its top, but the data shows no wall there and the ramp has no step. An editor who tries it in the game can settle it.
- The soft shadow along the outer foot of the bank and ridge is gone from the preview, as compose draws none where bare paper lies above the line. The other hills on this map have none either.

## The run of 2026-12-23, round r0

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

## The run of 2026-12-23, round r1
- F018: the ways under the two earth arches are covered ways, with paper floor and dashed sides. In r0 I followed the surveyor's note; the game map does cover them.
- F016: the way to East Sarutabaruta follows its bend to the north-east; the way to Port Windurst ends at x 610.
- F017: the canal's sides end on the fountain's outer ring, with no line along it. The ring is measured from the texture; the drawn fountain has to match it.
- Nothing else in the drawing changed. Walls that were split got the id of the traced line they run along.
