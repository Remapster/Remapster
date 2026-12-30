import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its original, and the three ways whose exits are gone are closed with nothing drawn behind them. The name Outpost came over from the original, but this zone has no outpost: that name should go. The small gap between dashes on the tunnel's closed end is still there.",
"remarks":{},
"coverage":{
"S1":"Castle gate closed by a built wall at x 526, where the walkable floor ends; nothing behind it. The bridge edge at 560,938, listed as not carried over, lies within about 1 px of the original's.",
"S2":"The tunnel is drawn as far as people walk, to x 788, with a dashed line round its end. The gap between dashes at the tip is still there (F001).",
"S3":"The road ends at a closed wall at x 1325, where the walkable floor ends at the new rocks. Floor-12, the road behind, is rightly gone, also its part in K-9 outside the listed box (E-11).",
"whole":"Beside the original only the three closed ways, their exit names and arrows differ. No other way, wall, road or water differs on the walkable floor, game map or texture. The name Outpost at H-9 is raised: this zone has no such marker. finish, labels, leaders and decor-check are clear."},
"new":[{"role":"decorator","cell":"H-9/b2","box":[1018,1112,1175,1149],"ids":["building.outpost"],"severity":"medium","category":"wrong",
"title":"Outpost is named, but this zone has no outpost",
"text":"The label building.outpost and its leader came over from the original, 112/0. Its note gives the reason: the zone's markers have an outpost at 1023,1128. That holds for Xarcabard (112). The markers of this zone, in brief.md and features.geojson, are only dynamis_threshold at 1322,1178. The leader's dot lies on bare snow: the texture map and 3D views show no camp or building there, and the game map prints no name. N-02 names an outpost that is in the zone's own markers, and T-03 keeps names only as far as the things are there. A player would look for an outpost that is not here. Right would be no label and no leader at this spot; labels.json is then empty again, as your handoff no-names-no-water says. If a remark of the editors wants the name in Dynamis too, cite it in your reply."}],
"changes":[{"id":"F001","status":"open","why":"Looked again at zoom 8: the dashes of wall-44 still leave a gap of about 3 px on the tip at 788,850. The line in drawing.svg is whole, so it stays a low one for compose."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 135/0

The three closed ways are right: the castle gate (D-7), the tunnel (F-7) and the road at the rocks (J-9, K-9) end where the walkable floor ends, and nothing is drawn behind the gate or the rocks.

One new finding, medium, for the decorator: the name Outpost (H-9) came over from the original, but this zone's data has no outpost marker and the spot is bare snow.

F001 stays open, low, for compose: a gap between dashes falls on the tip of the tunnel's closed end.

## Routes

This is an alternate, so only the ways near its spots and the new name were walked.

- Snowfield (H-9) to the castle gate, by G-8, F-8, E-7 and D-7: open between the crevasses and over the bridge; the gate reads as shut.
- Snowfield to the former tunnel to Uleguerand Range, F-7: it reads as a covered way with a dead end; close up, the gap at its tip (F001).
- Snowfield to the former road to Beaucedine Glacier, by I-9 and J-9: it reads as a dead end.
- Snowfield to Outpost, H-9: the leader ends on open ground with nothing there; raised.

## Unsure of

- Whether the editors want the name Outpost in Dynamis too. The label's note cites the remark outpost-name, which is not in this folder. It speaks of the zone's markers, and this zone has none for an outpost.
- E-11 asks for a wall at the end of a closed way. The tunnel's end has a dashed line of the covered way's class; I took that as right, as the last review did.
- The marker dynamis_threshold at 1322,1178 lies at the wall, so its icon will overlap the line. Its position is the data's.
""")
