# Report, review r0 of 9/8

No findings. The map has what the ticket asked for:

- The floor, rooms and loops behind the three coloured portals are gone.
- A wave stands across each corridor, from wall to wall: red at (992, 928), green at (1120, 992), blue at (928, 1056).
- Each corridor runs straight on behind its wave and fades out. The pieces are 48 px long; the ink is gone after about 35 to 40 px, as the fade ends before the piece does.

The hall, the south rooms and the stairs match the texture and the walkable floor.

## Routes

- Round hall to the red portal, H-8, H-7: open, ends at the wave and fades. Nothing raised.
- Round hall to the green portal, H-8, I-8: the same.
- Round hall to the blue portal, H-8, G-8: the same.
- Round hall to Beaucedine Glacier, H-8, H-9, G-9, G-10, G-11: through both south rooms and along the stairs, which climb to the south. The doorway at (1030, 1184) is narrow but open, as remark narrow-doorways asks. The way ends with arrow and name.
- The thin brown arcs across the four mouths of the hall could be taken for doors at first sight. The game map closes the circle the same way, and they are lighter than walls. Nothing raised.

## Less sure

- **Where the portals lead.** No name or mark says that the waves lead to map 9/9. Remark portal-waves wants it so.
- **Floor behind the portals.** The walkable data still counts it as reached, since its simulated walker knows no portals. I followed the remarks, which rest on a test in the game.
- **Staircase tone.** It climbs about 10 yalms to the zone line and keeps almost the floor's tone. The last review found one step of tone to be 15 yalms on this map, so I take it as meant (H-01).
- **End of the staircase.** The data goes on round a corner to (960, 1408), past the zone line. The map fades out before it, as the game map does.
