p='out/report.md';s=open(p).read()
i=s.index('## Routes')
head="""# Review r0 of 81/0, East Ronfaure [S]

All 43 drawn cells were looked at, and E-5 and E-6 for the city wall. The remark ticket-2026-12-31 is followed: the outer line of the city wall runs north beside the inner one to y 572. F005 (tree crowns on roads) is fixed. No new finding.

## Unsure

- **City wall, west side.** The game map has one line north of the west corner, and the data has none there. The second line rests on the ticket alone. I could not compare it with East Ronfaure (101/0), as that map is not in this folder.
- **City wall, east side.** From y 626, where the cliff meets wall-3, to y 572 only the inner line goes on, as on the game map. The ticket does not name this piece, so I raised nothing. An editor may want the second line there too.
- **tree-18 (H-7).** The top of its crown touches the edge of road-1 by about 0.1 square px. The road reads whole, so it is no finding.
- **Cheval River.** The name stands about 270 px east of the river, far from where the game map prints it. The decorator says its place was given in `water-names.json`, which is not in this folder. I raised nothing.
- **Closed valley in the west (G-9, F-9).** The data counts the valley behind the palisade as reached, but nobody found a way past. It stays closed, with pale lines behind.

"""
t=s[i:].replace("Raised: the crowns on road-2 and road-6.","The crowns on road-2 and road-6 are gone (F005).")
open(p,'w').write(head+t)
