import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='crag-over-walls']
h[0:0]=[
{"id":"crystal-link-short","for":["compose","reviewer"],"applies_to":{"box":[1156,586,1178,644]},"text":"The crystal chain crystal-ridge-1 runs exactly through the points of the remark crystal-ridges-as-chains, (1167,591) to (1167,639). compose lays one link on its 48 px, but draws it only about 39 px long: the use is 48 by 13.8 px, while the stencil's box is 34 by 12, so its height limits it. The link ends at about y 596 and 634, and about 5 px of wall-18 show as a thin spike at each end. Right is a link as long as its line, so that it hides the wall. The points of the line and of the wall are the editors' and were left."},
{"id":"crag-from-the-front","for":["reviewer"],"applies_to":{"box":[1080,584,1256,808]},"text":"By the remark crag-front-view the Crag of Mea is the stencil crag, 146 by 139 px, with the middle of its foot at (1168, 793). It stands for a building seen from above whose real foot is wider in the north, so plain floor is drawn where the data has parts of the Crag, such as its two northern feet at about (1108, 660) and (1228, 660). The gap of about 20 px between the crystal chain and the spire is meant too: the remarks give both places."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F005","reply":"fixed","text":"All three are kept and have about 3 px of clear paper to the wall, measured. rock-mid-3 is 10 % smaller, not 8 %: at 8 % with its peak in place only 1.8 px were clear. Its peak also moved by less than 1 px, and it keeps 2.6 px to rock-mid-2. rock-southwest-1 went 2.5 px east, pass-north-1 2 px south.","changed":["rock-mid-3","rock-southwest-1","pass-north-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, 117/0 Tahrongi Canyon, r0

## Feedback

- **crag-front-view**: done. The Crag of Mea is the stencil crag in its own size, with the middle of its foot at (1168, 793). It replaces crag, crag-west and crag-east.
- **crystal-ridges-as-chains**: done as asked, with one flaw left. The chain is one line from (1167, 591) to (1167, 639). compose lays a single link on it that is about 5 px short at each end, so the ends of the wall below show as thin spikes. This is in the handoff for compose.
- **labels-as-before**: the labels already stood where the remark puts them, and are unchanged. The leader of Crag of Mea ends inside the new Crag. The label check finds all six clear.

## Findings

- **F005**: fixed. The three mountains have about 3 px of clear paper to the wall. rock-mid-3 is 10 % smaller, as 8 % left only 1.8 px.

The rest of the decor is unchanged.

## Unsure of

- The crystal chain shows as one link, while the texture shows a ridge with a neck at about y 626. The points of the remark are 48 px apart, and compose makes a single link of up to about 50 px. A trial with a line 4 px longer gave three small links in its place; I put it back.
- Mountains that F005 does not name are also close to a wall: rock-southwest-2 and rock-southwest-5 have about 0.8 px, rock-mid-7 1.5 px and rock-southwest-4 1.9 px. rock-north-1 and rock-north-3 are 1.3 px apart. I left them.
- The data lists 58 drops, those I looked at along the banks of the dry channel, all with a way back up. The map has no red arrows there, as before. An editor may want some.
- By the remark labels-as-before, three arrows do not start exactly at the open end of their way: to Meriphataud Mountains, to the Maze of Shakhrami and to Buburimu Peninsula.
''')
