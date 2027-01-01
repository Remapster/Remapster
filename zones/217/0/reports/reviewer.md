# Review r1 of 217/0 (regeneration ticket #1933)

One low finding is open, F003 for compose: the name Jugner Forest stands far from the Maw in F-4. F002 is fixed: the gates in E-7 and D-11 have both their lines now. In r0 the 11 spots and the whole map were compared with the original, the data and the game map; r1 looked at the 14 cells round the changes.

## Routes

- Ludiwa Spring (F-5) to the closed tunnel in F-4, by the gate in F-4: open up to the gate, which has both lines; the tunnel reads as a dead end. Still open: nothing ties the name Jugner Forest in F-3 to the Maw (F003).
- F-5 to E-7 and its closed tunnel, by F-6 and the bridge in F-7: clear; the gate in E-7 has both lines since r1 (F002).
- E-7 to Lake Jaroia, by E-8, F-8, F-9 and G-9; over the footbridge to the island in G-10: clear.
- Lake Jaroia to D-11 and its closed tunnel, by F-10, F-11 and E-11: clear; the gate in D-11 has both lines since r1 (F002).
- D-11 to the dead end in D-12, and from E-12 by the tunnel to Memjar Spring (F-13): clear; the drop in E-12 has its arrow.
- Lake Jaroia to the closed tunnel in J-12, by H-11 and the ramp in I-11: the ramp reads as open. Its heights confirm it.
- G-5 to the fort in K-6, by H-5, the bridge in H-6, I-7, the gate in I-6 and the tunnel in J-6: clear; the gate has both lines.
- The fort to the north, K-5: closed at the gate, nothing behind it.

## Unsure of

- **The gates.** The 3D view shows the gates in E-7 and D-11 with their wings shut. Whether the four doors open in this zone I could not see in the data. They keep their openings, as the data has a door at each; K-5 has none and is drawn closed.
- **Place of the Maw's name.** `svgq.py labelspot` finds room centred at (768, 462), 34 px from the Maw. This replaces the spot that F003 first named. The name is now in labels.json too, so the decorator may be able to move it; whether compose would keep that I do not know.
- **Drops.** From the last run's report, not looked at again: G-8, E-10 and E-11 have drops in stops.geojson without a red arrow. The original has none there either, and the game does not differ.
- **The lighthouse in L-5.** The game map does not draw it. It stays as in the original.
- **Drops without a line.** The tool lists 333 beside walked floor that the original's list does not have. I read the 40 tallest by their positions, not in pictures: most lie on the shore and cliffs in K-5, out of reach, and on the walls of the five gates. Some are single spots 1 yalm long on cliffs. The other 293, 5 yalms or less, I did not go through.
