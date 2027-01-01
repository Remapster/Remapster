import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='small-drops':
        e['text']="The drops check lists 42 short drops beside walked floor with no line. The tallest, 6.9 yalms at (1243,693), is an ice column about 2.5 px across, far under the 9 square yalms of W-08. The next are at most 2.5 yalms high: lumps of rock 1 to 2 px across, most of them at the ice doorways. They are left out as clutter; none closes a way."
i=[e['id'] for e in h].index('rock-pillars')+1
for n,(w,box) in enumerate([("J-5 and J-6",[1238,683,1259,725]),("G-9",[854,1131,875,1173])]):
    h.insert(i+n,{"id":"free-rocks-"+("east","south-west")[n],"for":["decorator","reviewer"],"applies_to":{"box":box},
    "text":f"The two small closed outlines in the wide bend at {w} are rocks with stalagmites on them that people walk round (W-08, F001), not holes, so they have no mark and bare paper inside. Floor is free on both sides, about 5 px on the narrow side: keep it clear. The game map draws neither. The two wide bends are the same piece of cave in the game, so their rocks have the same shape."})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"Each of the four rocks has one small closed natural outline, with the floor taken out inside and no hole mark. The outlines follow the steep part in the height map, about 7 by 10 px in J-5 and 5 by 11 px in J-6, and the same in G-9. About 5 px of floor stay free on the narrow side and more on the other. The smaller cones stay out.","changed":["floor-1","wall-2","wall-3","wall-4","wall-5"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Leujaoam Sanctum, map 69/2: cartographer, round r0 of 2026-12-31

This round answers one remark and one finding on the finished drawing. Only the four rocks were added; the rest is as it was.

- **ticket-2026-12-31 and F001, done**: four rocks that stand free in the two wide bends now have a closed natural outline with bare paper inside: `wall-2` (J-5), `wall-3` (J-6), `wall-4` and `wall-5` (G-9). Their floor is taken out of `floor-1`. They have no hole mark. I checked them in the height map and in 3D: they rise up to about 4 yalms above the floor, and floor stays free on both sides, about 5 px on the narrow side.
- The two bends are the same piece of cave in the game, so the rocks in G-9 have the same shapes as those in J-5 and J-6.
- **Left out on purpose**: the smaller cones, as F001 says; the rocks in the north-west corner of each wide bend, which join the shelf along the wall; and an ice column at (1243,693), about 2.5 px across.
- **Checks**: no loose ends, all ten doors and all ways to other maps open. The drops check still lists short drops at small lumps of rock, which are left out as before.

## Unsure

- The rocks are at the lower limit of W-08: about 10 px long, but only 5 to 7 px wide.
- From the last run, still open: whether the ways past the passages should have solid or dashed sides. They are solid, which is what the style guide now says for caves.
""")
