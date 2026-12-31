import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='shells-thin']
R=["reviewer"]
h+=[
{"id":"banner-on-sea","for":R,"applies_to":{"feature":"banner"},"text":"The banner of Jeuno (N-16) stands on the open sea east of the coast, at 80 % of its size: the place nearest to the exit to Lower Jeuno that svgq.py banner gives. No place at full size was offered. The exit label Lower Jeuno stays, as it names the zone; the tool names no label to take out."},
{"id":"crystal-chains-laid","for":R,"applies_to":{"box":[1324,772,1488,1384]},"text":"Five crystal chains in place of the five shells, through the points of remark crystal-ridges-as-chains. The south end of crystal-chain-2, the north end of crystal-chain-3 and part of crystal-chain-4 lie over the rock wall, as the remark's points do."},
{"id":"partings-arrow","for":R,"applies_to":{"feature":"drop-partings"},"text":"One small red arrow across ledge-tf6445 at (579, 1297), pointing north, as remark partings-drop-arrow asks. The cartographer's handoff suggests about (593, 1316); the remark's place was kept."},
{"id":"maw-name","for":R,"applies_to":{"box":[900,670,1140,785]},"text":"New: the name Rolanberry Fields [S] for the Cavernous Maw (N-02). The brief has the Maw at (960, 772), set by hand and not exact, which is on the rock wall here. The dot stands on the floor about 20 px east of it, clear of both walls. The name stands outside the wall, as trees and road fill the floor there."},
{"id":"brutus-beside-chain","for":R,"applies_to":{"box":[1270,1270,1370,1340]},"text":"svgq.py labels reports Brutus's Field on wall-16 and crystal-chain-5. Only the empty lower right corner of its box lies there; the letters are clear of the chain in the preview."},
]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F005","reply":"fixed","text":"The finding is right. hill-27 stands 8 px further east and 6 px further south, and hill-47 6 px further south. Both are clear of their walls in the preview.","changed":["hill-27","hill-47"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 110/0, round r0, regeneration

## This round
- The ticket: the banner of Jeuno stands on the open sea in the east, at 80 % of its size, at the place nearest to the exit to Lower Jeuno that `svgq.py banner` gives. None was offered at full size.
- crystal-ridges-as-chains: done. Five crystal chains through the given points, in place of the five shells.
- partings-drop-arrow: done. A small red arrow across ledge-tf6445 at (579, 1297), pointing north, at 0.4 of its size.
- F005: fixed. hill-27 and hill-47 stand clear of their walls.
- New name: Rolanberry Fields [S], at the Cavernous Maw in H-6 (N-02), with a leader.
- Both names Crawlers' Nest moved, as a grid line ran through or along Map #1 and Map #2 (N-05). The one in F-14 now stands left of its arrow; the one in the west is 21 px higher.
- Brutus's Field is 3 px higher, and Great Jeuno Bridge 2 px further east, for room to the lines beside them.
- The label of the exit to Pashhow Marshlands is as it came from master. Sea, ponds, road, trees and huts are as before.

## Unsure
- The Maw: its place in the brief is not exact and lies on the rock wall. The dot is on the floor about 20 px east of it.
- Brutus's Field stands in a narrow place between the rock and the crystal chain. `labels` still reports it, for the empty corner of its box.
- The place of the banner: on the sea, beside Great Jeuno Bridge and not beside Market Bridge, which leads to Jeuno.
- The leaders of the two fountains: names of ponds usually have none, but without one it is not clear which pond is meant.
- Three exit labels in the north lie on the sea, as the bridges end there.
- No stairs: none were seen in the texture in the first run, and I did not search again.
- The huts at (801, 1410) and (1185, 1632) are in the texture, but not on the game map.
""")
