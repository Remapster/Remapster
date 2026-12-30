# Review r1 of map 103/0, Valkurm Dunes

The 12 cells of this round looked at (all 74 in r0). F006 is fixed; no new finding, none open.

## What the ticket asks for

**Done.** The decorator moved `palm-selbina-1`, `palm-selbina-2` and `palm-selbina-3` to the open sand east of the road (H-8). The road is seen without a break from the outpost to its end at about 916,1086, and the nearest frond ends about 11 px from it. The group is clear of the cliff and the ledge. Nothing else on the map changed.

No other palm covers a road. The nearest is `palm-oasis-2` (I-7), whose frond ends about 2 px above it.

## Routes

- La Theine Plateau to the outpost, by K-5, L-6, K-7, J-7, I-7, H-7: clear; the road is whole, also round the oasis palms.
- Outpost to Selbina, by H-7, H-8, G-8, G-9: walked again in r1; clear, the road leads the eye to the way south and the exit is open. F006 was raised here in r0.
- Outpost to the northwest dunes, by G-7, F-7, E-7, D-6, C-6: clear, with open ways round the cliff block and the ledges.
- Northwest dunes to Gustav Tunnel, by C-6, C-7, B-7, B-8: clear; both covered ways have open mouths.
- Main dunes to Whitebone Sands, by F-8, F-9, E-9: clear; the dashed stub there ends blind in the data as well.
- Main dunes to Siren Sands, by H-8, I-8, I-9: walked again in r1; clear, with room on all sides of the moved palms. The dashed stub ends blind in the data too.
- Oasis to Konschtat Highlands, by I-8, J-8, K-8, K-9, L-10, L-9, M-10, M-11: clear; the way passes north of the ledge in J-8, and the covered way joins both parts.

## What I am unsure of

- **The palm group's place.** Its middle stands about 75 px east of where the game map has it. There is no room west of the road or in its bend; a few px nearer would be possible, but not worth a finding.
- **Grid lines through two names.** y 1600 touches OF in the sea's name, y 1216 the foot of Selbina. The given position (N-14) and the remark `selbina-label` go before N-05, so I raise neither.
- **The coast past the end of the data**, and how far the west sea goes: neither the data nor the game map settles it. I go by the handoffs.

## What the checks print and why it is fine

- `reach` and `doors`: nothing to look at.
- `labels`: only the two grid lines above.
- `lint`: 11 loose ends: ledges people walk round, and cliffs and coasts that end at the sea or the map's edge.
- `leaders` and `decor-check`: the leader of Outpost ends in the guard house, which has no room, and the house lies on its own wall on purpose.
- `drops`: 62 beside floor the data calls walkable. I read the 40 tallest and cropped only two spots, round Gustav Tunnel's mouth and the stub at Siren Sands. By their places the rest are hilltops and terrain ends behind the cliffs, tunnel sides, the outpost and the wreck.
- The two drops the brief lists (I-9, B-8) are cliff tops above the sand and need no red arrow.
- B-13, A-14, B-14 and C-14: the shape on the game map is its compass. Ours stands top left.
