import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']=='crag-over-walls']
h.append({"id":"arrows-as-feedback","for":["reviewer"],"text":"The remark labels-as-before gives the place of the four exits and of Crag of Mea, with their arrows and the leader. So on purpose: the arrow to Meriphataud Mountains starts at (847, 368), about 45 px west of the open end of its way at (890, 352); the arrow to the Maze of Shakhrami points east from the bend of the covered way, while the way's open end is north at (1424, 544); the arrow to Buburimu Peninsula starts about 10 px south of its way's end; the leader of Crag of Mea has no dot and ends in the open middle of the crag, which is no floor.","applies_to":{"box":[830,280,1540,1040]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
ids=["rock-northwest-1","rock-northwest-2","pass-north-9","pass-north-10","pass-north-11","pass-west-4"]
json.dump([{"id":"F004","reply":"fixed","text":"All five are kept and now have about 3 px of clear paper to the wall and to the next mountain. pass-north-11 went 6 px west, pass-west-4 5.5 px west, pass-north-9 4 px east; pass-north-10 went 2 px east with it, as their feet would have come within 2 px. In the narrow northwest rock a shift alone was not enough: both mountains are now 10 % smaller than the stencil, mirrored, and stand at different heights, the western one higher.","changed":ids}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 117/0 Tahrongi Canyon, r0

## Feedback

- **labels-as-before**: done. The four exits and Crag of Mea have the positions, line widths, arrows and leader the remark gives, and Crag of Mea is a region now. Ahropahgo Pass is where it was. The ids and the spelling are those of today. The label check finds all six clear.

## Findings

- **F004**: fixed. The five mountains have about 3 px of clear paper round their feet. The two in the narrow northwest rock are 10 % smaller than the stencil, mirrored, and stand at different heights. pass-north-10 moved 2 px to make room.

The rest of the decor is unchanged.

## Unsure of

- With the places of the remark, two arrows do not start at the open end of their way: to Meriphataud Mountains about 45 px west of it, to the Maze of Shakhrami beside the bend. The arrow to Buburimu Peninsula starts about 10 px south of its way's end. I followed the remark.
- A few mountains that F004 does not name also stand close to a wall: the right foot of rock-mid-3's stencil box side at (1051, 945) touches it, and rock-southwest-1, -2, -5 and pass-north-1 have 1 px or so. I left them.
- The pale road now shows between the ledges of the channel in the preview, so the old handoff on it is gone. F003 is for compose and I did not touch it.
""".replace("the right foot of rock-mid-3's stencil box side at (1051, 945) touches it","the left foot of rock-mid-3 touches it at (1051, 945)"))
