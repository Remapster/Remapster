# Xarcabard [S], 137/0: cartographer, round r0 (regeneration ticket #177)

I went on from the last drawing. Only the places below changed.

## The ticket: crevices on the terraces (W-12)
- wall-52 to wall-60 and wall-62 are widened to both sides, to about 12 px along their middle part. Parts that were wider keep their width. The floor is cut to the new edges.
- wall-61 was as narrow in places, so it is widened too, though the ticket does not name it.
- The last 12 to 16 px of each tip narrow to a point and are under 12 px wide. At full width, some neighbours would have come within 3 px of each other. Now at least 8 px stay between them, line to line. Only wall-60 and wall-57 come closer, 6 px as before. Nobody gets through there: the ground drops 7 to 8 yalms and unseen walls stand along it. The line was missing, so ledge-2 now joins the two.
- wall-52 and wall-61 go 5 to 6 px further north into the rock, where the texture shows the crevice going on.
- 14 short wall pieces that ran along the old edges are out: wall-15, 18, 21, 22, 24 to 27, 29 to 32, 34 and wall-tdb616.1 (wall-15 is F002). The outlines of the pits replace them.

## Remarks
- far-cliffs-whole: done, with the points given. wall-82 is one closed outline. wall-83 is the lower line and wall-95 the upper one, which ends on the dark wall at (853, 1076). Elsewhere they stay 7 px or more from it.
- southeast-crevice: done, as the pit wall-94, with its west side on wall-23. Its east side goes to x 704 instead of 699, so that it has the 12 px of W-12. The floor there is unchanged.

## Findings
F002, F003 and F004 are fixed. F001 is done in part: ledge-1 is drawn along the drift that had no line, but ledge-t589aa stays, because the height map shows a step of 4 to 5 yalms there. See replies.json.

## Unsure
- ledge-t589aa: the walkable floor runs across it, the heights and barriers.geojson say nobody crosses. A try in the game would settle it.
- Whether the narrow tips are wanted, or the full 12 px to the very end, with less floor between the crevices.
- Whether the southeast crevice should keep the 699 of the remark.
- From the last run, not looked at again: where the two ways under rock at (944, 1219) and (1265, 831) begin and end, and cliff pieces from the game map, good to a few px.

## Checks
`svgq.py finish`: both exits are reached. It still lists 47 loose ends (cliffs and ledges that end in the open), 39 drops beside walked floor with no line, the tallest 3.7 yalms, and door _3t0 as having no line. I did not go through the drops one by one this round.
