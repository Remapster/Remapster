import json
ids=json.load(open('scratch/ids.json'))
json.dump([{"id":"F002","reply":"fixed","text":"Agreed: one tower, one style. All floor is rm-f-floor_built and all walls are rm-s-wall_built. The corridors are straight with clean corners, the round halls and the spiral stairs are arcs, and the great hall is five arcs of one radius with a straight edge in the south-east, as its floor is laid out. The door openings, both passages, the open west end at x 576 and the way in to the stairs are where they were. ledge-18 stays and now ends at x 1080, on the round wall of the stairs. I could not see 184/1 to 184/3 here, so please compare the lines at both passages.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='stairs-top': e['text']=e['text'].replace('x 1043 to 1077','x 1043 to 1080')
    if e['id']=='plain-walls': e['text']="The walls bulge by about 1 yalm every few steps, small pillars stand along the halls, and the short flights at F-7 and I-8 are up to 3 yalms wider than the corridor on each side. All of that is ruled straight or round on purpose. The reports of low drops along the bends are the foot of the leaning wall."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('**This round:**'); b=r.index('**Drawn**')
r=r[:a]+"**This round (r2):** F002 is fixed. The whole basement is drawn as built, like the floors above it: straight corridors, clean corners, round halls as arcs. Openings and passages did not move.\n\n**Before (r1):** F001: a ledge closes the end of the top turn of the spiral stairs, above the way in.\n\n"+r[b:]
r=r.replace("with natural walls: rock on both sides, rough ground.","with built walls and laid floor.")
r=r.replace("- The bulges of the rock wall (about 1 yalm) and the small pillars along the halls.","- The bulges of the wall (about 1 yalm), the small pillars along the halls, and the wider sides of the short flights at F-7 and I-8.")
r='\n'.join(l for l in r.split('\n') if not l.startswith('- Natural or built'))
r=r.replace("**Unsure**\n","**Unsure**\n- Whether the lines meet those of 184/1 exactly at both passages: that map's drawing is not in this folder.\n").replace("cartographer, r1","cartographer, r2")
open('out/report.md','w').write(r)
