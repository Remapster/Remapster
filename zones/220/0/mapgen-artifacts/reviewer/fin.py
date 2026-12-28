import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and reads well: rail, both flights of stairs, wheelhouse and the dashed cabin match the heights and the texture. All three remarks are followed. One blemish that nobody sees on the finished map is left: the floor outline floor-1 crosses itself under the wheelhouse."
d['remarks']={"surveyor:wheelhouse-roof":"followed","cartographer:cabin-dashed":"followed","decorator:no-sea":"followed"}
d['new']=[{"role":"cartographer","cell":"G-10/d1","box":[923,1152,1025,1332],"ids":["floor-1"],"severity":"low","category":"correctness","title":"floor-1 crosses itself under the wheelhouse",
"text":"The points of floor-1 on the port side of the wheelhouse are in the wrong order: after (1025,1152) come (923,1230), (935,1197), (957,1171), (986,1156) and then (923,1332), so the outline crosses itself. On the starboard side the points follow the wheelhouse in order. floor-3 covers the spot, so the finished map shows nothing of it. Right is (1025,1152), (986,1156), (957,1171), (935,1197), (923,1230), (923,1332), the mirror of the starboard side. Change only the order of these points. Also in: G-9, H-9, H-10."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 220/0

One low finding: the outline of floor-1 crosses itself under the wheelhouse. It does not show on the finished map.

What I am unsure of:

- **Title.** The banner reads "FERRY". The run is for a change to title.json on master, but that file is not in my folder, so I could not compare the two. Someone should check that this is the title master has.
- **Way down to the Lower Deck.** The stairwell in the cabin shows only as a dashed rail, open at its north end. The flight is left out because it lies wholly under the upper deck (F-08). A player may not see that people go down there. I raised no finding, as the rule covers it.
- **Cabin door.** The solid curve of the wheelhouse lies across door _640, one storey above it. The label Cabin and the gap between the dashed ends show the way in, but at first sight it can look closed.
- **Tone.** Main deck (7.2) and upper deck (11.2) have the same tone, as mapgen's steps are 15 yalm. The stairs and the names tell them apart.

The door check lists seven doors. Six (_643, _64u, _64v, _64w, _64x, _64y) are on the Lower Deck; the seventh is _640, above.
There is no game map for this map, so I judged it by the heights, the texture and the traced walls only.
""")
