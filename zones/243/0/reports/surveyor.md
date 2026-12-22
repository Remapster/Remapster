# Ru'Lude Gardens, 243/0: notes on the trim

No notes from people and no open findings in this round.

## Layers

- **gardens**: the plaza, the quadrangle, the auction house, and the palace's ground floor with rooms 438 to 441. This is what the game's map draws.
- **gallery**: the palace's upper floor. It lies over the ground floor of the hall, so it needs its own picture.
- **embassies**: the lower level: the quadrangle, the three embassies (rooms 431 to 436) with their back passages under the paving, and the underpass to the Mog House lifts.

## What is not counted as floor

- Strips behind the counters of rooms 431, 433 and 435 (118 square map units in all). The walkable data has them on the black stand-in boxes (`dammy_..`); the rooms' models have nothing there.
- The tops of the three gate arches (26) and the beams of the three small gates (10).

Marking the stand-in boxes by name was tried and taken back: it took the real room floors out of the count as well (887).

The embassies target takes in the quadrangle. With only the rooms, passages and underpass the layer showed 97.4%, under the gate: the stand-in boxes leave a thin empty rim round each room, which no trim can fill. The quadrangle is on the same level and shows in the layer, so it belongs there, but it also lifts the share to 98.4%.

## Unsure

- The strips behind the counters: taken as no floor from the data and the picture, not checked in the game.
- The tracer gives lines for the embassy rooms in gardens and gallery. `city_deepest_line_yalm` 5 took away only 7 of 207 lines in gardens, so the default stays.
- Whether the gallery should be a picture of its own or an inset is for the later roles.
