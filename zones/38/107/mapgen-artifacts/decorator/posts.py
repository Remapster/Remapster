import json
u="242,144; 266,144; 242,168; 266,168; 242,192; 170,216; 194,216; 242,216; 290,216; 314,216; 338,216; 170,240; 194,240; 218,240; 338,240; 170,264; 338,264; 170,296; 194,296; 314,296; 338,296; 170,320; 194,320; 314,320; 338,320"
p=[tuple(4*int(v) for v in q.split(",")) for q in u.split(";")]
p+=[(1064,768),(1064,864),(1256,960),(872,1280),(872,864),(1160,960),(1160,1280)]
assert len(set(p))==32
p.sort(key=lambda q:(q[1],q[0]))
r="".join(f'<rect id="post-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x-6}" y="{y-6}" width="12" height="12"/>\n' for i,(x,y) in enumerate(p,1))
s=open("out/decor.svg").read(); k='<g id="arena" data-name="Arena">\n'
assert s.count(k)==1 and "post-1" not in s
open("out/decor.svg","w").write(s.replace(k,k+r))
json.dump([
{"id":"no-wood-here","for":["reviewer"],"text":"Remark wood-round-the-arena: the data shows no wood. The rim is flat grass tufts over the void, seen in 3D from the middle and at the north, south-west, east and south rim. So none is drawn, and nothing stands round the rim.","applies_to":{"box":[384,448,1664,1600]}},
{"id":"seven-more-posts","for":["reviewer","cartographer","surveyor"],"text":"32 posts are drawn, not the 25 the surveyor lists. Seven pale ones have no dark stain at the foot, so the texture map hides them; they show in the height map and stand on the floor in 3D: px 1064,768; 1064,864; 1256,960; 872,1280; 872,864; 1160,960; 1160,1280. The first five are broken stumps, the last two tall.","applies_to":{"box":[640,544,1408,1312]}},
{"id":"left-out-round-the-arena","for":["reviewer"],"text":"The ruined beams over the posts are no floor and are not drawn. The large ruined tower and the pillars south of the arena stand apart across the void, off its floor; they are left out, as nothing is drawn round a single arena (T-06).","applies_to":{"box":[384,448,1664,2048]}},
{"id":"no-labels","for":["reviewer"],"text":"labels.json is empty: there is no game map, no exit and no named place in the data.","applies_to":{"box":[384,448,1664,1600]}}
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Decorator, map 38/107 (Apollyon), r0

- Remark `wood-round-the-arena`: no wood drawn. The data shows none: the rim is flat grass tufts with void behind, in the texture map and in 3D.
- Landmarks: 32 square stone posts on the floor, paper inside. 25 are the surveyor's; seven pale ones without a stain at the foot come from the height map and were each looked at in 3D.
- No water, stairs, one-way arrows or labels: the data has none to show.
- Left out: the broken beams over the posts, the other islands, and the ruined tower and pillars to the south across the void (T-06).

Unsure of:
- Whether the editors want the ruined tower to the south. It is the largest thing seen from the arena, but stands off its floor.
- Whether the posts, five of them only stumps, should all look alike. They do now (L-01).
- Whether another arena of this zone has the same shape (T-07). Only this map is in the sandbox.
""")
