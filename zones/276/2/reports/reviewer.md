# Review r1, map 276/2 (Ra'Kaznar Inner Court)

The 20 cells this review needs were seen; all 84 were seen in r0. One new finding, for the decorator.

- **I-8, fixed (F001)**: the west way has the name Ra'Kaznar Turris and an arrow. The map now has what the ticket asks for.
- **J-8, fixed (F002)**: the teleport to Cirdas Caverns has a name.
- **J-7, medium, new**: that name hangs midway between two chambers of the same shape and can be read as the name of the wrong one. It needs a leader. I had suggested this place myself in r0.

## Routes

- Ra'Kaznar Turris (I-8) east by J-8 to K-8, north to the chamber at J-8 (teleport to Cirdas Caverns), and south by K-9 to the end chamber at L-9: open all the way. Raised in r0: neither exit had a name; both do now. Walked again in r1. Raised: Cirdas Caverns can be read as the name of the chamber in J-7.
- North part, D-5 by E-6, E-4, F-4, F-6, E-7 to the gate end at D-7, and by E-8 to the chamber at F-8: open, clean.
- North part, F-4 by G-4, H-5, I-4, J-5 to K-5, then K-6, L-6 to M-5 and M-7; back by J-7, H-7 to F-6: open, clean.
- West part, D-8 by D-9, D-10 to the gate end at C-10, and by E-10 to the hall at E-9: open, clean.
- Southwest part, E-12 by E-11, F-11 to G-10, and by F-12, G-12 to H-11 and H-13: open, clean.
- South part, I-11 to I-12: open, clean.
- Southeast part, J-10 by K-10, K-11, K-12 to J-13, and by L-12 to M-12: open, clean.

## Checks that said NOT OK, and why they are fine

- Doors: `_7oc` is reported as closed by wall-5. Those are the two sides of a corridor narrower (12 px) than the game's box for the door (19 px). Nothing crosses the way.
- Drops: 16 beside walked floor have no line, and 52 more have one just off. I went by the list and the handoffs, not by a look at each: they are at the door bars, at the feet of the frames and pillars, and at the small stones in the halls. The game map draws none of these.
- Reach: the six parts are apart in the data and on the game map.
- `stops.geojson` has 17 unseen walls, each 0.3 long, at the carved stones in the chambers. None crosses a way.

## What I am unsure of

- **Cirdas Caverns, J-8**: E-04 speaks of a door, a gate or a boat. Whether a teleport gets a name is for the editors; if not, only this label goes, and the new finding with it.
- **The ten teleports to 276/1**: the list of exits now explains the four gate ends (D-7, C-10, E-12, K-10) and the six end chambers with a red plate. They stay in the zone, so they get no label. The gate ends are closed, as on the game map. A player with only this map cannot see that these lead on.
- **I-8 leads to two places in the brief**: Ra'Kaznar Turris in the table of exits, 276/0 in the table of passages. I went by the ticket. A passage gets no label.
- **The apostrophe**: straight in the label Ra'Kaznar Turris, curved in the title. The style guide says nothing on it, so I raise nothing.
- **The central shaft**, H-8 to I-9, is a thin outline without a fill, as on the game map. This map has no floor or depth there, so I did not judge it as a pit (W-12).
- **Height tones**: the halls at about -90 yalm look almost like the main floor at -100. I raise nothing.
