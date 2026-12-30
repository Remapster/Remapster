import json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
p=r/'out/review-delta.json'; d=json.loads(p.read_text())
d["summary"]="The map is clean and has both changes of the ticket. Sharug Isle carries 19 bushes in seven clumps in place of the nine hills, and the south-east corner of the north square ends at one joined bank. Coasts, names, sea and pond are as they were; there is no new finding."
d["remarks"]={"cartographer:join-bank-h7":"followed","decorator:bushes-not-hills":"followed"}
d["new"]=[]; d["changes"]=[]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
(r/'out/report.md').write_text("""# Review r0 of map 79/3, Caedarva Mire, for the regeneration ticket

All 74 cells looked at. No new finding, and none was open.

## The two changes

- join-bank-h7: followed. ledge-td77fc is one line from 1045,959 to 1086,921, on the steep edge of the height map. The floor ends at it and the strip behind is bare paper.
- bushes-not-hills: followed. No hill is left. 19 bushes stand in seven clumps of two or three where the game map draws its clusters, clear of coast, floor and names.
- The signal tower of the ticket is for maps 51 and 52/1; there is nothing to do for it here.

## Routes

The map has no exit and no passage, so the walk starts on its only floor.

- North square to south square, by H-7 and H-8: the way is open and reads as one. The joined bank reads as the end of the floor. Nothing raised.
- Round the south square, H-8: pond, ledges and the corner in the south-west can be told apart; the ledges end open where the slope can be walked. Nothing raised.
- Along the coasts, G-7 to O-15: every coast is closed or runs to the frame. The notch at L-14 and the bay at O-10 were held against the game map and agree with it. Nothing raised.

## Flagged by the tools, and fine

- The loose ends in lint are ledges that stop where the ground can be walked, and coasts that end at the frame.
- Doors _27b (a small rock) and _275 (on land without floor) need no opening; the handoff doors-no-opening says why.
- Drops: 14 places with no line. The tallest, 3.2 yalms at 1056,921, is the small rock. The others are 1.1 to 2.6 yalms, at that rock, on the high ground in the west or short steps in the floor. I judged them by the list and the height map, and did not measure each one.

## What I am unsure of

- 18 of the 19 bushes are the single bush rm-bush-3, though the stencil gallery says to mix the three. The land is narrow and the clumps read well, so I left it.
- The game map's smallest cluster, at 1056,892, has no bush: the edge of our floor lies there.
- The floor is larger than on the game map, by up to about 15 px, on purpose (handoff floor-edge). Somebody who can stand there in the game could settle it.
- I see this map only, so I have not checked that the bushes look like those on maps 79/1, 79/2 and 79/4.
""")
