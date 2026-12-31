import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairs-as-treads':
        e['text']="The game map draws single dark lines at the top of the spiral, at y 1216, at x 960 and 1088, and at the foot of the way north at about y 1275. They are the ends of the flights, so they are drawn as the first and last tread, faint like the others (F-08)."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
json.dump([
 {"id":"F002","reply":"fixed","text":"stair-spiral-1 now runs from (1204, 847), on the line of the core, to (1214, 890) on the kerb, as decorator:top-tread-to-core asks. In the preview it touches the core like the treads after it.","changed":["stair-spiral-1"]},
 {"id":"F003","reply":"fixed","text":"Three treads added below stair-north-1, at y 1267, 1272 and 1276, each from wall-14 to wall-15 and wider toward the corners, as decorator:north-flight-foot asks. The height map climbs from there. The treads above are unchanged.","changed":["stair-north-11","stair-north-12","stair-north-13"]}
],open('out/replies.json','w'),indent=1); open('out/replies.json','a').write('\n')
open('out/report.md','w').write("""# Middle Delkfutt's Tower, map 157/5, decorator, round r0

A run for a regeneration ticket. Two remarks and two findings, all done; the rest of the decor and the label are as in the last run.

## Remarks and findings
- decorator:top-tread-to-core, F002: the top tread of the spiral (stair-spiral-1) begins on the core at (1204, 847). Its other end stays at (1214, 890).
- decorator:north-flight-foot, F003: three treads added at the foot of the flight north, at y 1267, 1272 and 1276 (stair-north-11 to -13), from wall to wall. The treads above stay.

The cartographer's new wall across the south corridor (wall-17) touches no tread or label.

## Unsure
- The spiral has no dashes along its rims to show that the steps go on to map 157/4, which the dungeon page of the style guide asks for at spiral stairs. The treads already follow the whole curl of the game map, and no remark or finding asks for them, so I added none.
- The arms: water on the game map and in the data's flag, dark stone in the texture. They could be pits instead.
- The outer wall comes from the game map alone. It is centred on the floorplan, about 6 px from where it is printed.
- The north half of the spiral has no data on this map; its treads follow the game map's curl.
- "Fifth Floor" could meet the title banner, which the preview does not show.
""")
