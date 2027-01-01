# Decorator, map 108/0 Konschtat Highlands, round r0

This run answers the regeneration ticket and finding F003. Only three windmills moved; everything else is as it was.

## Remarks
- **ticket-2026-12-31**: checked first, and it holds: the sails of all three mills lay over the road. Each mill moved south with its sails: mill-8 by 8 px, mill-9 by 6 px, mill-11 by 5 px.
- **crag-front-view**, **crag-leader-crossing**, **crystal-ridges-as-chains**, **rock-off-road** and **trees-bare** were carried out in the last run. Nothing of theirs changed.

## Findings
- **F003** is fixed, as above.

## Unsure
- mill-8 is clear of the road by only about 0.4 px, measured from the edge of its line. I kept to the 8 px asked for, as it must move no farther than it has to. The road's edge is soft, so it reads as clear.
- "Abyssea - Konschtat" came in on master, and I left it where it is. It stands 46 px from the maw it names, with no leader, and `svgq.py labels` mentions that.
- The chain in J-7 still has the one point more than its remark lists, (1258, 880), so that it begins at the Crag. The handoff explains it.
- `svgq.py leaders` still reports the leader of Crag of Dem: it crosses the road and one wall, as on the game map.

## Checked
- I measured all 14 mills against the road: none touches it.
- All seven labels are clear, and `decor-check` finds nothing.
- I looked at the moved mills close up, and at the whole map beside the game map.
