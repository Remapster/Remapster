import json
c=[("F001","The red arrow crosses ledge-1 at (1056, 941) and points south, with its tail on the junction and its head on the lower floor. It is 56 by 20 px, those on 200/2 are 47 by 16.8 px. That hardly shows from map to map, and the way down reads the same on both."),
("F002","The bend north of y 830 is now the way past the exit. It ends at y 768 and fades out with dashed sides, as on 200/2, and the exit's arrow starts at its end."),
("F003","The piece west of x 1280 is now laid floor between straight walls, from y 1050 to 1062 as on 200/3. Its sides lean in by 1 px towards the arch, which hardly shows.")]
json.dump({"format":"remapster-review-delta/1","summary":"All three findings are fixed on the maps. The five maps fit together, the changed spots on 200/1 and 200/14 match 200/2 and 200/3, and nothing new was found.","new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in c]},open('out/review-delta.json','w'),indent=1)
p='out/report.md';s=open(p).read()
i=s.index('## What I am unsure of')
s='''# Zone review r1, zone 200 (Garlaige Citadel)

F001, F002 and F003 are fixed. Nothing new. In this review I looked at 200/1 and 200/14, which changed, and compared them with 200/2 and 200/3.

'''+s[i:]
a=s.index('- **Which of the two exits'); b=s.index('- **The door between')
s=s[:a]+'''- **The two exits to Sauromugue Champaign** now both fade out along the bend, as 200/2 did from the start. If the editors would rather see the bend with full walls, both maps have to change.
- **The broken stairs on 200/1, at (1056, 941).** The decorator notes a block of rubble at the west wall, 1.0 yalm high, by which people may be able to climb back up. The stairs on 200/2 look the same in the 3D view. If it works in the game, the red arrows are wrong on both maps. Only a check in the game settles it.
- **Size of the red arrows**: 56 by 20 px on 200/1, 47 by 16.8 px on 200/2. I let it pass.
'''+s[b:]
s=s.replace('## How I checked\n\nI looked','## How I checked\n\nIn r0 I looked')
open(p,'w').write(s)
