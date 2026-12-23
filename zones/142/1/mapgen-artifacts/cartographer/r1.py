import json
ids=['ledge-t0e864']+[f'ledge-{i}' for i in range(1,12)]
json.dump([{"id":"F002","reply":"fixed","text":"Each of the eleven rocks listed now has a closed ledge, rm-s-wall, 6 points each, set along its hole in walkable.geojson. ledge-t0e864 is closed round the long rock. The floor runs on under them. The rocks of 15 to 20 square yalms have no line, and the pool at 1258,902-1299,925 has no ledge.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for i,e in enumerate(h):
    if e['id']=='ridge-ledge':
        h[i]={"id":"rock-ledges","for":["decorator","reviewer"],"text":"Twelve closed ledges stand in the floor of the great, north-east, small and middle caves: rocks people cannot walk up, drawn the same way as on map 142/2. The game map leaves them out. The floor inside each is an island on purpose. Rocks under about 20 square yalms have no line, because they are only 7 to 10 px here."}
json.dump(h,open('out/handoff.json','w'),indent=1)
t=open('out/report.md').read()
a=t.index('- The ridge in the great cave');b=t.index('- Traced lines dropped')
t=t[:a]+'- Twelve rocks standing in the floor have closed ledges, though the game map leaves them out (F002, below).\n'+t[b:]
t=t.replace('and the low mounds inside the caves have no line','and the rocks under about 20 square yalms have no line')
a=t.index('- `reach`');b=t.index('- `drops`')
t=t[:a]+'- `reach`: all three exits reachable. It names twelve islands, the tops of the twelve rocks, on purpose.\n- `lint`: nothing found.\n'+t[b:]
a=t.index('- Whether the editors want the ridge');b=t.index('- Tone:')
t=t[:a]+'- Whether the editors want the rocks, which the game map leaves out.\n'+t[b:]
t=t.replace('# Yughott Grotto (142/1), round r0\n\nFirst drawing. There was no feedback and there are no findings to answer.','# Yughott Grotto (142/1), round r1\n\n## This round\n- F002, fixed: a closed ledge round each of the eleven rocks it lists, and `ledge-t0e864` closed round the long rock. Nothing else in the drawing changed.')
open('out/report.md','w').write(t)
