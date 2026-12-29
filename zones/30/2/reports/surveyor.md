# Surveyor's report, 30/2 Riverne - Site #A01, r0

## The trim
One trim, `islands`: the central land and the floating islands around it. No two walkable floors lie over each other, so one is enough.

- Removed: trees, bushes and flowers. They hid the ground and its ledges.
- Marked as not floor, nothing removed: 16 flat collision slabs inside the islands' rock, and the tops of small rocks that float loose beside the islands.
- No `cut`: it measures from the walkable floor, which the central land lacks, so it would slice that land at a made-up height.

Cover: passes, 98.2% (at least 98% is needed). What stays hidden is mostly floor under the islands' rims and boulders.

## Needs a decision: the central land has no floor data
*Added 2026-12-29: settled by tries in the game client, at the request of Akaden. The walkable data is right. The central land has no collision floor, nobody walks there, and home point 1 is on 30/1, not here. The drawing shows this land as pale outlines without floor. What follows is the surveyor's text from before the tries.*

The central land is most of this map, and home point 1 stands on it. The walkable data holds one 8 by 8 unit tile of it. No trim can change that. **The cover's pass is for the islands only.** I checked the central land by eye against the game map: the outlines the game map draws there all show. I could not see why the data lacks it. It is best looked at before the cartographer draws, since floor, walls and heights are worked out from that data.

## Unsure of
- The slabs. The data counts them as reached floor and the style guide does not name such a thing. I left them out because they have no mesh, lie buried under the grass and stick out past the visible edge. Without this the cover was 84%.
- Which parts of the central land people can walk on: only the game map tells.
- The margin is thin: 98.2% against 98%.
- The wall preview has over 1000 lines, many round loose floating rocks. I did not tune the tracing.

## Remarks and findings
None this round.
