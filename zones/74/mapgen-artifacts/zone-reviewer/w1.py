import json
why={
1:'The four platforms at (832, 960), (1088, 960), (832, 1216) and (1088, 1216) are the dark square with paper, the circle and four posts, as on 74/2, 74/3, 74/4, 74/6 and 74/7.',
2:'All five platforms are there; the one in the crossing has its four posts, those in the halls have none.',
3:'The three platforms are there; the north and the south one have posts, the middle one has none.',
4:'The squares have the dark outline and paper inside, and look like those of the other maps, apart from 74/5.',
5:'The north platform has its four posts, and both discs are light circles of r 5. The slim columns of platform-great stay out, as on every other low platform.',
6:'All five are squares with a circle; those at (960, 928), (1088, 928) and (1066, 1034) have posts. The squares keep clear of the walls and of the turned arrows.',
7:'Eight wide and four plain columns stand at the places named, as light circles.',
8:'The octagon walls are gone and the floor is closed; the light circles stand there.',
9:'The sixteen columns stand round the four platforms, as in the halls of 74/5.',
10:'All twelve columns are there, ten wide and two plain.',
11:'All ten wide columns are there.',
12:'All twelve doorways are short necks and open, like those of the other maps.',
13:'All 22 doorways are short necks and open, and the chambers and corridors stand apart.',
14:'All six doorways are short necks and open.',
15:'The three doorways of the north corridor are necks like the rest of the map, and open.',
16:'The necks are 8 px wide now, as on the other maps, and the walls still join.',
17:'The lines are 14 px long and clear of the corridor walls.',
18:'The lines are 14 px long and clear of the corridor walls.',
19:'Both balconies have an arrow on each side, the east one mirrored, as on 74/7.'}
new=[{"map":"74/5","role":"decorator","cell":"I-7","box":[950,886,1098,1162],
"ids":["north-east-hall.platform","centre-hall.platform","south-west-hall.platform"],
"severity":"low","category":"design","title":"Platforms are now a thin brown outline without paper, unlike on the other six maps",
"text":"In the last review these three squares were rm-f-paper rm-s-building, and the other maps were asked to follow them. They do now, but here the squares have become rm-s-decoration with no fill, so 74/5 is the only map that draws the platforms otherwise (Z-01, L-01). Give all three rm-f-paper rm-s-building again. centre-hall.platform is also 18 px wide, so its four posts poke out at the corners; make it 20 by 20 px, from (1014, 1014) to (1034, 1034), as crossing.platform on 74/2. The circles and posts are right and stay. If there is a reason for the change, say it in the reply, as it would hold for all seven maps. Also in: H-8, G-9."}]
json.dump({"format":"remapster-review-delta/1","summary":"The seven maps now look drawn by one hand: platforms, columns, doorways, stairs and arrows agree, and all 19 findings are fixed. One small thing is new: the platforms of 74/5 lost their dark outline and paper, while the other six maps took them over. No passage on foot was found between the maps.","new":new,"changes":[{"id":f"F{k:03d}","status":"fixed","why":v} for k,v in why.items()]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('''# Zone review r1 of zone 74 (Arrapago Remnants)

All seven maps changed, and I looked at all of them again. The 19 findings of r0 are fixed: platforms, columns, doorways, stairs and arrows are drawn in the same way on the maps, with one exception.

## New

- **Platforms of 74/5** (low): in r0 they were the model for the other maps, a dark square with paper inside. In this round their outline became thin and brown, without paper. The other six maps now have the drawing 74/5 had. I do not know why it changed: the replies in my files do not mention it. It is low because a player still finds the platforms; 74/4 had the same difference in r0, at the same severity. A low finding alone starts no round, so it may stay for the pull request.

## What I am unsure of

- **No passages.** `passages.json` is empty, and I found no way on foot from one map to another. The platforms may be warps, but nothing in my files says so or where they lead.
- **Platforms and columns are not on the game map.** Drawing them is a choice I made in r0. If the editors want them left out, they should go from all seven maps.
- **The doorways.** The game map draws the corridors at full width; the necks come from the data.
- **Not raised:** loose pieces of floor far below 74/2, which look like scenery, and the nearly even height tone of 74/1, whose floor climbs about 20 yalms.
''')
