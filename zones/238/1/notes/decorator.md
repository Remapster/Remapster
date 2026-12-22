# Decorator notes, 238_1 Windurst Waters, round 1

No notes (decorator.notes.json) and no findings this round.

## What I drew

- **Water**: every pond the game map shows in green, as `rm-f-pond`, from water.webp minus the drawn floor, grown a few px under the shore so the cartographer's walls make the edge. Lily-pad holes dropped. The Aurastery's inner pool included.
- **Landmarks** (gold fill, as the game map fills them, kept inside the walls): Optistery twin buildings and their roof bridge, the two Culinarians' Guild huts, Ensasa's Catalyst Shop hut, Timbre Timbers Tavern, Rarab Tail Hostelry, the two Acolyte Hostel blocks, the Aurastery twin buildings and their bridge. The three arches at the residential gate as outlines.
- **Decorations**: dashed trail outlines for the grass paths east of the river (from the texture), and the sunken plaza before the residential gate in the game map's outline.
- **Labels**: every name the game map prints, at the printed place where it fits; the exits moved next to their arrows as the game map sets them. Each move has its reason in `note`.

## What I am unsure of

- The Blacktea River south of y 1440 is on the game map but not in the data or the floor, so I left it out and moved its label up beside the river ponds.
- The leaders cross the pond shores (the buildings are on islands); this breaks the one-crossing rule, but it is how the game map leads them.
- The game map has an arrow with no label on the south road (about 836, 1636). No exit in exits.json matches it, so it has no label.
- Huntsman's Court and Acolyte Hostel are one size smaller (region) to fit between walls and grid lines.
- The faint paving ring in Huntsman's Court is not drawn: it would run through the court's label.

## Round 2

- The drawing changed round the Acolyte Hostel and at the Aurastery pond's north-west shore. I clipped water.aurastery-w to the new floor; nothing else of mine was touched.
- F001: moved the West Sarutabaruta arrow north of the context road. F003: added a dashed trail along the Odin's Gate road's west edge. F004: moved the Catalyst Shop label above the floor edge. F006: added the south road's trail edges and the game map's unlabelled down arrow.
- Unsure: the south arrow has no text, because no file names where it leads.

## Round 3

- The drawing gained shore floor north of the Optistery (floor-901, floor-902, wall-1905), and the hostel ridge became one line. I clipped water.pond-nw and water.pond-ne to the new floor. path.odin-west still ends on the road at the new shore.
- hostel-ridge: I drew no rock decoration beyond the ridge, because the game map draws only the one line there.
