import json
json.dump([
{"id":"F009","reply":"fixed","text":"The dot stays at 1245,1023. The leader now goes by 1273,984 level to the name at 1400,978. It crosses only wall-tefd77, at 1325,984, about 11 px north of the tunnel's mouth, and touches no part of the tunnel. The name moved 6 px west and 11 px south, clear of Carpenters' Landing. It is in labels.json now, so svgq.py labels and leaders check it.","changed":["teleport.maw_abyssea_left:217"]},
{"id":"F010","reply":"fixed","text":"The name stands in two lines, Jugner / Forest [S], on the bare paper east of the brook, at x 1078 to 1176, y 1364 to 1419. The leader goes from 960,1440 by 1027,1389 level to the name and crosses only wall-tf8aef and the edges of the brook. It passes about 9 px over the tip of tree-41. The way to Davoi is free. The name is in labels.json now, so the checks see it.","changed":["teleport.maw_present_right:82"]}
],open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','a').write('''
## Round r1 (2026-12-31)

exits.json now brings two names of its own, Abyssea - Vunkerl and Jugner Forest [S]. Both had a leader in a bad place. They are in labels.json now, with their ids, dots and links.

- **F009, fixed:** the leader of Abyssea - Vunkerl runs over the floor north of the tunnel to Carpenters' Landing. It crosses one wall and leaves the mouth open.
- **F010, fixed:** Jugner Forest [S] stands east of Vadout Brook in two lines. Its leader crosses the brook and one wall, and the way to Davoi is free.

Nothing else changed. The label check is clear for all 14 names.

### Unsure

- The tail of the J in Jugner comes within about 2 px of the end of its leader.
''')
