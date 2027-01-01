import json,re
s=open('out/drawing.svg').read()
rings={}
for w in ('wall-14','wall-16','wall-20'):
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"/>'%w,s); rings[w]=m[1]
    s=s.replace(m[0],m[0].replace('data-layer="walls"','data-layer="walls" data-pit="1"'))
def add(f,ws):
    global s
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"/>'%f,s)
    s=s.replace(m[0],m[0].replace(m[1],' '.join([m[1]]+[rings[w] for w in ws])))
add('floor-1',['wall-14']); add('floor-2',['wall-16','wall-20'])
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id'].startswith('well-'):
        e['text']="F008: the ring round the middle of the spiral stairs is the rim of an open shaft, and the shaft is a pit (W-12): brown inside the ring, with no floor there. Floor of 157/8 lies below, but the rim, 1.2 to 1.6 yalm over the floor beside it, keeps people out, so it is no hole. The game map leaves the middle plain; the rule of 2026-12-30 goes before that. The way down is the flight. This replaces what was said here for F001."
    if e['id']=='warp-pad-ledge':
        e['text']+=" By the brief's exits it leads to Upper Delkfutt's Tower (158). It is a teleport, so no wall is opened for it and nothing is drawn on context."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"The three rings have data-pit=\"1\", and the floor inside them is taken out of floor-1 and floor-2, right along the ring. The lines are as they were. well-ne, well-se and well-sw give the new reason.","changed":["wall-16","wall-20","wall-14","floor-1","floor-2"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('## This round'); b=r.index('## The drawing')
r=r[:a].replace('round r2','round r0 of the run of 2026-12-31')+"""## This round
- F008: the open middles of the three spiral stairs are pits now, filled brown by compose, and the floor is cut out there. The ring lines did not move. This goes before the game map, which leaves the middles plain.
- The ticket asks for the name of Upper Delkfutt's Tower at the warp pad. That is the decorator's. Nothing in the walls or floors changes for it, as the pad is a teleport inside the chamber.

"""+r[b:]
open('out/report.md','w').write(r)
