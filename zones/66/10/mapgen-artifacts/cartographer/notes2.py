import json,re
p='out/handoff.json'; o=[e for e in json.load(open(p)) if e['id']!='log-bridges']
for e in o:
    if e['id'].startswith('banks-'):
        e['text']=e['text'].split(', so the corner steps')[0]+'. The corner steps run on under the log bridges into small gullies at the wall, and nobody can climb out of them. The game map draws none of these lines.'
    if e['id']=='passages':
        e['text']='Three doors lead to maps 66/6 (two) and 66/9 (one). The game map draws no way past them. The short ways past them are marked as covered, so their sides are dashed (F002).'
o.append({"id":"log-bridges","for":["decorator","reviewer"],"text":"37 short log bridges carry the ledge walk over the gullies at the hall corners (F001). They are built floor on floor-L1 with no edge lines of their own: at 5 px wide two solid edges would fill them. The very short lines between a log and the wall are the gully's sides and are meant. Where a gully ends right at the wall, that line is missing on purpose.","applies_to":{"box":[780,780,1204,1140]}})
json.dump(o,open(p,'w'),indent=1)
s=open('out/drawing.svg').read()
logs=re.findall(r'id="(floor-\d+)" data-layer="floor-L1"',s); hid=re.findall(r'id="(wall-\d+)" data-layer="walls-hidden"',s); ctx=re.findall(r'id="(floor-\d+)" data-layer="context"',s)
json.dump([
{"id":"F001","reply":"fixed","text":"You are right, the gullies are real and I had left them out. All 37 log bridges are drawn, at the places and sizes measured in the texture map, as rm-f-floor_built on floor-L1. The ledge line now opens at each gully, and the gully's two sides run under the log on walls-hidden and on to the wall. I cannot see 66/4 from here, so I followed your description: the logs have no edge lines of their own.","changed":logs+hid},
{"id":"F002","reply":"fixed","text":"data-covered is now \"yes\" on all three ways, and the preview shows their sides dashed. The ids are new, as the floors were numbered again.","changed":ctx}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Report, map 66/10, round r0\n\nNo remarks or findings were open.','''# Report, map 66/10, round r1

## This round
- F001, fixed: the 37 log bridges at the hall corners are drawn. The ledge line opens at each gully, and the gully's sides run under the log to the wall.
- F002, fixed: the three ways past the passages are marked as covered, so their sides are dashed.
- The rest is as in r0, but floors and hand-drawn lines have new numbers, and some ledges are now in several pieces with other traced ids. The outline has a few added points where gully sides meet it.''')
r=re.sub(r'- The small pockets behind the log bridges.*\n','',r)
r=r.replace('## Unsure\n','## Unsure\n- The logs have no edge lines, as F001 describes them. I could not compare with 66/4 itself.\n')
open('out/report.md','w').write(r)
print(len(logs),len(hid),ctx)
