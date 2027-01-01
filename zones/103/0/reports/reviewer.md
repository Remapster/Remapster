# Review r0 of map 103/0, Valkurm Dunes

All 74 cells looked at. One new finding, low, for the decorator; nothing else open.

## What the ticket asks for

- **Abyssea - Misareaux: done.** The name stands on the sand north of Siren Sands and its leader crosses no line. It is a tight fit, though: the upright line runs about 5 px beside the name Siren Sands and about 9 px beside the cliff. I raised that as low.
- **Dynamis - Valkurm: done.** Small and pale, clear of walls and names. Its slanted leader crosses the cliff line once, which N-11 allows. The place in the remark, 944,908, lies inside the cliff by the heights and the texture, so the dot on the sand in front of it is right.

## Routes

- La Theine Plateau to the outpost, by K-5, L-6, K-7, J-7, I-7, H-7: clear; the road is whole, also round the oasis palms.
- Outpost to Selbina, by H-7, H-8, G-8, G-9: clear, the road leads the eye to the way south and the exit is open.
- Outpost to the northwest dunes, by G-7, F-7, E-7, D-6, C-6: clear, with open ways round the cliff block and the ledges.
- Northwest dunes to Gustav Tunnel, by C-6, C-7, B-7, B-8: clear; both covered ways have open mouths.
- Main dunes to Whitebone Sands, by F-8, F-9, E-9: clear; the dashed stub there ends blind in the data as well.
- Main dunes to Siren Sands, by H-8, I-8, I-9: clear; the Abyssea leader by the cliff raised as a low finding. The dashed stub ends blind in the data too.
- Oasis to Konschtat Highlands, by I-8, J-8, K-8, K-9, L-10, L-9, M-10, M-11: clear; the way passes north of the ledge in J-8, and the covered way joins both parts.
- Outpost to the way into Dynamis, in G-7: clear; the slanted leader leads to the sand in front of the cliff.

## What I am unsure of

- **How much the Abyssea leader matters.** It can be read, and it does what the remark asks, so I call it low. An editor may be content with it as it is.
- **The palm group's place.** Its middle stands about 75 px east of where the game map has it. There is no room west of the road or in its bend; a few px nearer would be possible, but not worth a finding.
- **Grid lines through two names.** y 1600 touches OF in the sea's name, y 1216 the foot of Selbina. The given position (N-14) and the remark `selbina-label` go before N-05, so I raise neither.
- **The coast past the end of the data**, and how far the west sea goes: neither the data nor the game map settles it. I go by the handoffs.

## What the checks print and why it is fine

- `reach` and `doors`: nothing to look at.
- `labels`: the two grid lines above, and the empty corner of `palm-selbina-1`'s box beside Abyssea - Misareaux; no frond touches the letters.
- `lint`: 11 loose ends: ledges people walk round, and cliffs and coasts that end at the sea or the map's edge.
- `leaders` and `decor-check`: the Abyssea leader crosses only the empty edge of the text box of Siren Sands. The leader of Outpost ends in the guard house, which has no room, and the house lies on its own wall on purpose.
- `drops`: 62 beside floor the data calls walkable. This time I read only the 17 tallest and made no crops of them; the ground drawing has not changed since the last review, which looked closer. By their places they are hilltops and terrain ends behind the cliffs, tunnel sides, the outpost and the wreck.
- The two drops the brief lists (I-9, B-8) are cliff tops above the sand and need no red arrow.
- B-13, A-14, B-14 and C-14: the shape on the game map is its compass. Ours stands top left.
