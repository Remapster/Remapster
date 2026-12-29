import json
p='out/drawing.svg'; L=open(p).read().split('\n')
n=0
for i,l in enumerate(L):
    if 'id="floor-1"' in l:
        assert l.endswith(' Z"/>'); L[i]=l[:-3]+' M1110,1007 L1114,1014 L1118,1018 L1121,1015 L1117,1007 L1112,1006 Z"/>'; n+=1
    if 'id="ledge-5"' in l:
        L[i]=l.replace('data-layer="walls"','data-layer="walls" data-pit="1"'); n+=1
assert n==2
open(p,'w').write('\n'.join(L))
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hollow-northeast':
        e['text']='The hollow in the northeast way, about 4 yalm deep, is a pit (data-pit), as on maps 3, 5 and 13 of the zone (F002). This takes the place of the plain ledge asked for in F001. walkable.geojson counts its bottom as floor, but it is steep on every side and nothing goes on below. People walk past it on the west side. The game map does not draw it.'
        e.pop('meant',None)
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{'id':'F002','reply':'fixed','text':'ledge-5 has data-pit="1" and its shape is taken out of floor-1, so the finished map fills it. This replaces the plain outline F001 asked for, which said to add no pit mark. I took maps 3, 5 and 13 from the finding: this folder shows map 16 only.','changed':['ledge-5','floor-1']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r1\n\n- F001, fixed: the','round r2\n\n- F002, fixed: the hollow in the northeast way is a filled pit now, as on maps 3, 5 and 13. F001 had asked for no pit mark; F002 is the later word and makes the zone alike.\n- F001, fixed in r1: the')
r=r.replace('Nothing else changed since r0.','Nothing else changed since r0.').replace('- Ledges round the shelves beside the chasms, 2 to 4 yalm down, and round the hollow in the northeast way.','- Ledges round the shelves beside the chasms, 2 to 4 yalm down.\n- The hollow in the northeast way as a small pit.')
open('out/report.md','w').write(r)
