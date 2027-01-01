import json
ids=["water.channel-west","water.channel-middle","water.pool"]
json.dump([{"id":"F008","reply":"fixed","text":"All three shapes now have rm-f-pond in place of rm-f-water; their outlines are unchanged. I take the water for a pond, not a river: the brief lists all three parts as hollows with water, the game map tints them green, and the texture shows the dark water ending at about x 896, with the east tunnel's own ground beyond it. The short piece in the east tunnel belongs to water.pool, so it is green too, as on the game map, and still fades out to the east.","changed":ids}],
 open('out/replies.json','w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='fishing-cave-pond']
h.append({"id":"fishing-cave-pond","for":["reviewer"],"applies_to":{"box":[787,1115,934,1190]},
 "text":"The water of the fishing cave is a pond (rm-f-pond) in all three parts, as F008 and ticket-2026-12-31 ask, also where water.pool runs on into the east tunnel. That piece fades out at its east end like a river's, which is compose's doing and was so before. Only the fill changed."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','a').write('''
# Regeneration run of 2026-12-31, third ticket, r0

One new remark and one finding. Only the fill of three shapes in decor.svg changed; labels.json is unchanged.

- ticket-2026-12-31 and F008, the fishing cave: done. `water.channel-west`, `water.channel-middle` and `water.pool` have the pond's fill, `rm-f-pond`. It is a pond and no river: the brief lists all three as hollows with water, the game map tints them green, and the texture shows the dark water ending where the east tunnel begins.
- ticket-2026-12-31, the plank bridge: the cartographer's part. In the preview at zoom 6 both edges are straight and even. The five treads, the red arrow and the leader of Breakaway Bridge still fit the new pit lines, so nothing of mine had to move.
- ramp-drop-arrow (Bev): still as asked, unchanged.
- Unsure: the piece of water in the east tunnel is drawn after the game map; the texture shows bare ground there. It is part of `water.pool` and took the pond's fill with it.
- `svgq.py leaders` still reports the leader of Breakaway Bridge; see handoff `bridge-leader`. `decor-check` and `labels` are clean.
- What the earlier rounds list as unsure still holds.
''')
