import json
p='out/handoff.json'
h=[x for x in json.load(open(p)) if not x['id'].startswith('sea-data-end')]
r=["cartographer","decorator","reviewer"]
h+=[{"id":"sea-data-end-south","for":r,"applies_to":{"box":[152,278,296,336]},
"text":"The sea bed of the two bays stops in straight steps at y 328 (x 152 to 240) and y 336 (x 240 to 296), and at x 152 and 296. That is only the end of the data, no shore. The pale grey band along it is a higher sea bed, no beach. The game map has the Sea of Zafmlug going on from there to the west and south edges of the map, so its extent and its coast past these lines come from the game map."},
{"id":"sea-data-end-west","for":r,"applies_to":{"box":[16,176,64,280]},
"text":"The sea bed off the west beach stops in straight steps, at x 16 at the furthest, and at y 176 and about y 280. That is the end of the data, no shore, and the pale grey band along it is no beach. The game map draws no sea and no coast here, so how far this water goes on north and south is not known from the game map or the data."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p).read()
s=s.replace("## Remarks and findings","""## This run (regeneration ticket on water names and the sea)

- `trim.json` is unchanged: nothing hides the sea or the floor. The cover and the wall preview were run again, and the cover passes.
- New in the handoff: `sea-data-end-south` and `sea-data-end-west`. They say where the sea bed stops in the data, so that its straight ends are not taken for a shore. The names and the drawn sea belong to other roles.
- The cover now lists two patches no picture shows, 43.6 square map units at about 332,249 and 333,254. Nobody reaches them. They are parts of the cliff blocks that lie under the grass hill, and the game map draws nothing there, so they stay hidden.

## Remarks and findings""",1)
s=s.replace("99.99 % of the target is visible, and no patch of floor is listed as missing.","99.99 % of the target is visible. Two patches nobody reaches are listed as not shown: see below.")
s=s.rstrip()+"\n- How far the sea off the west beach goes on past the data: the game map leaves the whole beach out.\n"
open(p,'w').write(s)
