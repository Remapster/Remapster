import json,re
h=json.load(open('out/handoff.json'))
h=[e for e in h if not e['id'].startswith('shelf-') and e['id']!='footbridges']
h.insert(0,{"id":"footbridges","for":["decorator","reviewer"],"text":"26 wooden footbridges, 13 by 5 px, are small built floors on floor-L1 over the gullies between the corner terraces and the side terraces. They have no edge lines, as two would close up at this width. The short faint lines are the gully's two sides under each bridge, kept faint as far as the cliff, 3 to 5 px behind it. Draw no planks or stairs over them.","applies_to":{"box":[782,846,1198,1146]}})
h.insert(1,{"id":"corner-shelves","for":["decorator","reviewer"],"text":"The 13 corner shelves lie about 4 yalm over the hall floor and 4 yalm under the terraces. The gully under the bridges is the shelf running on to the cliff. The openings in the terrace edge are only under the bridges.","applies_to":{"box":[782,846,1198,1146]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
import xml.etree.ElementTree as E
ids=[e.get('id') for e in E.parse('out/drawing.svg').iter() if e.get('data-layer') in('floor-L1','walls-hidden')]
br=[i for i in ids if i.startswith('floor')]
print(len(br),len(ids))
json.dump([{"id":"F001","reply":"fixed","text":"All 26 bridges are drawn at the plank's place and size measured in the texture map: a small rm-f-floor_built floor each on floor-L1, with the gully's two sides under it on walls-hidden. The terrace edge no longer runs along the bridge: it opens there, so the gully shows as going on under it to the cliff. I have only 66/6 in my folder and could not lay it beside 66/4; I followed your description of it.","changed":ids}],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("round r0","round r1").replace("There were no remarks and no findings to answer.","No remarks.\n\n## Findings\n- F001, fixed: the 26 wooden footbridges are drawn, each a small built floor with the gully's two sides faint under it. The terrace edges now open at each bridge. The places come from the planks in the texture map. I could not see 66/4 from here, so the likeness to it is to be checked.")
s=re.sub(r"- The 26 footbridges.*\n","- Edge lines along the footbridges: at 5 px width they would close up.\n",s)
s=re.sub(r"- Whether the editors want the footbridges.*\n","- Whether the footbridges look the same as on 66/4, 66/7 and 66/9.\n",s)
s=re.sub(r"- `reach` reports.*","- `lint` reports free ends: the ramps and slopes, and ledges that end at a footbridge. They are right.",s)
s=s.replace('the kettle and the rings on the hall floors.','and the kettle. The rings on the hall floors are tree trunks (F002, the decorator\'s).')
open('out/report.md','w').write(s)
