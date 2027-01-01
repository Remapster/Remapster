import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='stairs-end':
        e['text']="The winding stairs go on north to the Ground Floor here, about 26 yalms above the hall and the terrace. Past the cut at y 1228 a piece of 44 px goes on between its two side walls and fades. It lies over the root's foot and the south-west corner of the terrace strip, so the floor and lines under it are left out on purpose. The short line across the terrace strip at y 1182 is the edge of that piece: in the game the strip runs on under the stairs to the wall at y 1228. Nobody steps from the terrace to the stairs here. Please put the passage's arrow or link at this end. The tone changes unevenly in the fade, as compose has only the heights of the hall and terrace there."
        e['applies_to']={"box":[1370,1140,1490,1240]}
    if e['id']=='root-feet':
        e['text']=e['text'].replace("The east foot leans on the wall and closes off the small corner behind it.","The east foot leans on the wall; its south part lies under the end of the stairs and is not drawn, so its outline is open to the south.")
h.append({"id":"tone-heights","for":["reviewer"],"text":"The highest tone is set to -1.19, not to the top of the stairs at -4: mg tone keeps at least 30 yalms over the main floor. The lowest and the main floor are not set.","applies_to":{"box":[563,840,1486,1690]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The stairs now go on 44 px north of the cut, over the root's foot and the terrace, between two side walls, and their floor fades. The floors and lines under that piece are taken out. The terrace strip is closed against it by a solid line at the side and the end, so nothing suggests a step from one to the other. Two limits: the side walls do not fade with the floor, as I drew them myself where compose found no free side; and the tone in the fade is a little uneven, as compose has only the lower heights there. The handoff stairs-end is rewritten.","changed":["floor-5","wall-2","wall-3","wall-1","floor-2","floor-3","wall-tba19b","wall-t5bd6c"]},
{"id":"F002","reply":"fixed","text":"Highest point set with mg tone, main floor left as it was. -4 is not possible: the scale keeps 30 yalms over the main floor, so it uses -1.19, and I set that. One step of tone is now 7.5 yalms, and the stairs climb through four shades, changing in the west, south-west and south-east. At K-10 the stairs are clearly lighter than the terrace.","changed":[]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a,b=r.split('## Unsure')
b=b[b.index('- **Water'):]
r=a+"""## Round r1

- **F001, top of the stairs:** the stairs go on 44 px past the cut and fade, over the root's foot and a corner of the terrace. What lies under that piece is left out, and a solid line closes the terrace against it.
- **F002, tone of the stairs:** the highest tone is set to -1.19, the nearest to -4 that `mg tone` allows. The climb now shows in four shades.

## Unsure

- **End of the stairs (K-10):** the piece past the cut hides about 35 by 44 px of terrace floor that people can walk on. Its side walls do not fade, and its tone is a little uneven.
"""+b
open('out/report.md','w').write(r)
