# Review r1, Promyvion - Mea (20/0), regeneration ticket #762

The 14 cells of this review were looked at; the other 72 have not changed since r0. F005 and F006 are fixed. There is one new finding for the decorator, medium: the name Hall of Transferrence stands between two islands and does not show which one it belongs to. I had named that place in F005 myself; seen on the wider map it is not clear enough without a leader.

## Routes

- North island to the Spire of Mea, by I-5, I-6, I-7: open through the gate at 1184,736, plain floor to the tower, the name beside it. Clear.
- North island to its northwest tip, by G-5, G-4, G-3: the neck near 930,545 is open, the tip closed in open air. Clear.
- North island to the round end, by K-5, K-6, L-6: the gate at 1440,736 is open. Clear.
- North island to its southwest tip and its two bays, by H-6, H-4, K-7: open. Clear.
- Northwest island from end to end, by D-5, E-5, F-5, G-6: open. The platform at 832,704 leads to the Hall of Transferrence. Its name is there since r1, but can be read as that of the west island's bay: raised.
- West island, by D-9, D-8, E-7, F-7, G-7, H-8: open. wall-8 is walked round at both ends. The pillars missing in r0 are drawn, and the strip between them and wall-8 still reads as floor. Clear.
- Southwest island round both pits, by E-10, F-9, G-10, H-10, H-11, I-13: the neck at 1058,1312 and the way between the pits are open, and so is the gate at 608,1312. Clear.
- Southeast island, by I-9, J-9, L-9, L-11 and by I-10, J-11, K-12: the neck at 1248,1375 and the gate at 1504,1376 are open. Clear.
- Between the islands nothing is drawn: people go by memory streams, as the handoffs say.

## What I am unsure of

- **The exit to the Hall of Transferrence.** Its place in the data is set by hand. That it is a teleport people leave by, not only a place of arrival, is my reading of the marker's name and of the platform. If it is only a place of arrival, N-02 wants no name. The first review did not raise it. If it is only that, the name goes, and the finding on it too.
- **F001, the two small gaps.** I accepted them as plain floor by W-12. No data proves that nobody can fall in.
- **Colour of the large pit** (wall-t6bf9d, H-11). It is brown by W-12 and still the heaviest thing on the map; the game map has plain paper there. The remark grid-signs-at-edges places three pieces in it as a brown opening, so I took the brown as wanted.
- **Loose pieces on the floor.** The thin broken walls on the north island and the bones in F-11, D-12 and L-10 stay out by W-08, as in the first review. I did not walk round each one in 3D again.

## What the checks flag and is fine

- `lint`: the seven loose ends are free wall ends of the ruin.
- `doors`: the 11 without a line lie in the floor and are no openings in a wall.
- `reach`: the four islands are meant.
- `drops`: 32 left, at most 4.6 yalms. By their places the tallest are bones; the rest are 2.2 yalms or less and at most 2.6 yalms long. I did not look at each in 3D.
- `labels`: Spire of Mea is 175 px from the exit's point, but stands beside the tower, as the remark spire-no-exit-arrow asks.
