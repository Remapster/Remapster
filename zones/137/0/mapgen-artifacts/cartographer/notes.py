import json
json.dump([
{"id":"F001","reply":"fixed","text":"ledge-t589aa is out. ledge-1 runs along the drift that blocks, from (1168, 1074) to (1190, 1078).","changed":["ledge-t589aa","ledge-1"]},
{"id":"F002","reply":"fixed","text":"The spur wall-15 is out, and wall-51 has a plain corner at (550, 950). The pillar now stands on plain floor, as its twin does.","changed":["wall-15","wall-51","floor-1"]},
{"id":"F003","reply":"fixed","text":"The crevice is a pit, wall-94, with its west side on the points of wall-23. It goes east to x 704, not 699, so that it is about 12 px wide (W-12). The floor beside it is unchanged.","changed":["wall-94"]},
{"id":"F004","reply":"fixed","text":"wall-74 now starts at (1150, 692) and wall-85 ends at (1120, 1258). Both taper to a point in the preview.","changed":["wall-74","wall-85"]}],
open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='crevices':
        e['applies_to']['box']=[540,840,706,1074]
        e['text']="The long shapes across the west terraces are deep crevices: pits (data-pit), no walked floor below. The ways up run round their ends. The game map draws nothing west of about x 640. wall-52 to wall-62 and wall-94 are drawn wider than the data has them, about 12 px, so that the brown shows (W-12); their tips stay narrower, to keep the floor between them open. So their lines lie up to 5 px off the edge in the texture and height map, on purpose. The narrowest floor between two of them is 6 px, between wall-60 and wall-57 at (663, 882); it was 6 px before too."
    if e['id']=='outer-cliffs-pale':
        e['text']+=" wall-82 (closed), wall-83 and wall-95 follow the remark far-cliffs-whole and the game map; the height map and texture do not show them. wall-95 ends on the dark wall of the field on purpose."
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Xarcabard [S], 137/0: cartographer, round r0 (regeneration ticket #177)

I went on from the last drawing. Only the places below changed.

## The ticket: crevices on the terraces (W-12)
- wall-52 to wall-60 and wall-62 are widened to both sides, to about 12 px along their middle part. Parts that were wider keep their width. The floor is cut to the new edges.
- wall-61 was as narrow in places, so it is widened too, though the ticket does not name it.
- The last 12 to 16 px of each tip narrow to a point and are under 12 px wide. At full width, some neighbours would have come within 3 px of each other. Now at least 8 px stay between them, line to line. The one exception is wall-60 and wall-57 at (663, 882): 6 px, as before.
- wall-52 and wall-61 go 5 to 6 px further north into the rock, where the texture shows the crevice going on.
- 13 short wall pieces that ran along the old edges are out: wall-15, 18, 21, 22, 24 to 27, 29 to 32, 34 and wall-tdb616.1 (wall-15 is F002). The outlines of the pits replace them.

## Remarks
- far-cliffs-whole: done, with the points given. wall-82 is one closed outline. wall-83 is the lower line and wall-95 the upper one, which ends on the dark wall at (853, 1076). Elsewhere they stay 7 px or more from it.
- southeast-crevice: done, as the pit wall-94, with its west side on wall-23. Its east side goes to x 704 instead of 699, so that it has the 12 px of W-12. The floor there is unchanged.

## Findings
F001 to F004 are fixed; see replies.json.

## Unsure
- Whether the narrow tips are wanted, or the full 12 px to the very end, with less floor between the crevices.
- Whether the southeast crevice should keep the 699 of the remark.
- From the last run, not looked at again: where the two ways under rock at (944, 1219) and (1265, 831) begin and end, and cliff pieces from the game map, good to a few px.

## Checks
`svgq.py finish`: both exits are reached. It still lists 45 loose ends (cliffs and ledges that end in the open), 43 drops beside walked floor with no line, the tallest 5.1 yalms, and door _3t0 as having no line. I did not go through the drops one by one this round.
""")
