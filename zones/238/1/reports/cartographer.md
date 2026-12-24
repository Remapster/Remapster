# Windurst Waters 238/1, cartographer, r1

## This round
- F010: the roads across the land, the hostel's court and the platform west of the moat are natural ground. Bridges, boardwalks, stairs and the hostel's paved terraces stay laid floor.
- F012: the lines of the unreachable south-west causeway at Aurastery step back.
- F013: the parapet before the residential gate is closed at both notches.
- The brief changed only by the notes handed on from r0; nothing to draw from it.

## From r0

The drawing was made from the traced lines (`scratch/build.py` writes it).

## Drawn
- Odin's Gate and its road, Huntsman's Court with its three inner ponds, all piers and decks, the south boardwalk, the roads in the east, the residential gate, Aurastery with its causeway, the Acolyte Hostel terraces.
- Built walls at courts, piers and decks; natural ones at road banks and shores.
- The way past the exits to West Sarutabaruta and Windurst Walls and the passage south.

## Kept from earlier runs
- F002: the ridge round the Acolyte Hostel is one line without a gap.
- F005: the north-west shore of the Aurastery pond runs on without a gap.
- F007: both banks beside the Odin's Gate road have a shore line at the water's edge.

## Left out on purpose
- The grass hills, which the data calls walkable and the game map leaves empty.
- All rooms and the upper floors on them: the game map fills every one of these buildings with gold (R-06). Their empty groups are gone.

## Moved
- The Blacktea River's south end follows the data, not the game map.
- The main height of the tone is set to 3 yalm: the hills, which are not drawn, had put it at 14.1.

## Unsure
- The hostel's raised platforms are paving with patches of grass; they are laid floor for now.
- Whether people can really walk up the grass hills. If so, floor is missing there.
- Whether the river should bend west in the south, as on the game map.

## What the checks still say
- `reach`: no floor at four passages to 238/2: two are the grass hills, two are the river.
- `doors` and most `drops`: the gold buildings and the hills.
- `lint`: ledges that end where stairs level out, and the river's banks at the edge of the data.
