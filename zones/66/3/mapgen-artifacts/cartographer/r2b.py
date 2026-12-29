import json,re
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
d['corner-planks-drawn']['text']="The 22 small wooden bridges at the court corners are drawn (F003): each a laid floor of about 13 by 5 px on floor-L1, with the two sides of the gully under it on walls-hidden. The ledge runs along the bridge's inner side and stands for its edge there. The rock side has no edge line, and the gap of 2 to 4 px left between bridge and rock is not drawn: a line there would run into the wall. The drops the tools report at these spots are these gaps."
d['passages']['text']="All four passages run through rock tunnels to a door. They are open here, although the game map closes the tunnels at the ends to 66/1, 66/6 and 66/8 and leaves out the tunnel to 66/4. Their sides past the edge are dashed (data-covered yes), as on the zone's other maps (F004). The door frames leave about 6.5 px of a tunnel that is 9 px wide between its lines; a jamb would show by 1 px, so none is drawn. The same holds for the doors at 896,992 and 1056,1088."
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
t=open('out/report.md').read()
def s(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
s('round r1\n\nRound r1:','round r2\n\nRound r2: F003 and F004 are fixed. The 22 small wooden bridges at the court corners are drawn, with the sides of the gully faint under each, and the ways past the four passages have dashed sides. Nothing else changed.\n\nRound r1:')
s('- The gap of about 4 px between each small corner plank and the rock. The terrace runs on there as plain floor.','- The gap of 2 to 4 px between each small corner bridge and the rock. The terrace floor runs on there, and the bridge has no edge line on that side.')
s('only the bridges are built.','only the plank bridges, large and small, are built.')
open('out/report.md','w').write(t)
new=open('out/drawing.svg').read(); old=open('scratch/r1.svg').read()
ids=lambda x:set(re.findall(r'<(?:path|poly\w+)[^>]*? id="([^"]+)"|<(?:path|poly\w+) id="([^"]+)"',x))
add=sorted({a or b for a,b in ids(new)-ids(old)},key=lambda i:(i.split('-')[0],int(i.split('-')[1])))
cov=re.findall(r'<path id="([^"]+)" data-layer="context"',new); print(len(add),add[0],add[-1],cov)
json.dump([{"id":"F003","reply":"fixed","text":"All 22 are drawn at their measured places, each a rm-f-floor_built floor on floor-L1 with the gully's two sides under it on walls-hidden. The ledge along the inner side stays as the bridge's edge; the rock side has no line, as it would run into the wall. I cannot see 66/4 from here, so please compare the look.","changed":add},
{"id":"F004","reply":"fixed","text":"data-covered is \"yes\" on all four ways, and their sides are dashed in the preview.","changed":cov}],open('out/replies.json','w'),indent=1)
