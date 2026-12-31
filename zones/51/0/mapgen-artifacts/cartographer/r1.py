import re,json
from shapely.geometry import Polygon,Point
f='out/drawing.svg';s=open(f).read()
for i in('wall-t65229','wall-329','floor-33'):
    s,n=re.subn(rf'<path id="{i}"[^>]*/>\n?','',s);assert n==1
for g in('eastern-watchtower','ghuluf-watchtower'):
    s,n=re.subn(rf'<g id="{g}"[^>]*>\s*</g>\n?','',s);print(g,n)
open(f,'w').write(s)
P=[Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)]) for r in re.search(r'id="floor-1".*? d="([^"]+)"',s)[1].split('Z') if r.strip()]
for c in((784,591),(432,1010),(1616,944)):
    print(c,'floor whole under tower:',sum(q.contains(Point(c).buffer(14)) for q in P)%2==1, [1 for q in P if q.exterior.distance(Point(c))<13])
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='towers':
        e['text']="The three watchtowers have no plan in the drawing any more (F024): the floor runs on under them, and only their upright landmarks show them. Giwahb (784, 591), Ghuluf (432, 1010) and the eastern one (1616, 944). The eastern one has the door _1f0 on its west side, at (1611, 944). With its outline gone, no line and no opening is drawn for that door; this is meant."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F024","reply":"fixed","text":"The octagons wall-t65229 and wall-329 and the outline floor-33 are taken out. The floor below them had no hole, so it runs on unbroken under all three towers. The opening for the door _1f0 went with floor-33. The handoff entry towers says so.","changed":["wall-t65229","wall-329","floor-33"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace(', round r0\n\n## Changed\n',''', round r1

## Changed in r1

- **F024**: fixed. The plans of the three watchtowers (wall-t65229, wall-329, floor-33) are out, and the floor runs on under the towers. The opening for the door _1f0 went with them; the upright towers show the places.

## Changed in r0
''').replace('Coast, tunnels, watchtowers and tone','Coast, tunnels and tone').replace('- Openings for the doors _1f1','- The outline of the eastern watchtower and its door _1f0, though the brief lists its floor as a room (F024).\n- Openings for the doors _1f1').replace('the hollow, the islet and the insides of two watchtowers, all meant','the hollow and the islet, both meant').replace(', as before.\n- `measure',', all meant.\n- `measure')
open('out/report.md','w').write(r)
