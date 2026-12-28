import re,json
p='out/drawing.svg';s=open(p).read()
def setd(i,d,cls=None):
    global s
    s,n=re.subn(r'(<path id="%s" class=")([^"]+)(" data-layer="[^"]+" d=")[^"]+'%i,lambda m:m[1]+(cls or m[2])+m[3]+d,s); assert n==1,i
west='986,1324 984,1334 986,1344 984,1354 986,1364'.split(); east='1094,1324 1096,1334 1094,1344 1096,1354 1094,1364'.split()
far=re.search(r'id="wall-t0896f".*? d="M([^"]+)"',s)[1].split(' L')
top='1094,1324 1073,1319 1075,1311 1072,1305 1063,1292 1035,1296 1027,1293 1016,1296 1004,1306 1007,1319'.split()
assert far[0]==west[-1] and far[-1]==east[-1]
D=lambda c:'M'+' L'.join(c)
setd('floor-24',D(top+west+far[1:]+east[::-1][1:-1])+' Z')
setd('wall-51',D(west),'rm-s-wall'); setd('wall-52',D(east),'rm-s-wall')
g=re.search(r'<g id="south-islet".*?</g>\n',s,re.S)[0]; s=s.replace(g,'')
keep=[l for l in g.split('\n') if 'id="wall-' in l]
i=s.index('id="wall-51"'); e=s.index('\n',i)+1; s=s[:e]+'\n'.join(keep)+'\n'+s[e:]
for k in range(61,71): s,n=re.subn('<path id="wall-%d" '%k,'<path id="wall-%d" data-unreached="1" '%k,s); assert n==1
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='south-strait':
        x.pop('meant',None); x['text']='The southern beach is one floor from north to south. People wade through the shallows in its middle (about y 1337 to 1351, 0.4 yalm deep), so the floor goes on over them and water there lies under it. The shore lines at x 986 and 1094 stand where the deep bays begin.'
    if x['id']=='no-exit': x['text']='The map has no exit, so svgq.py reach counts all of its floor as an island. All clearings and beaches hang together through the tunnels.'; x['applies_to']['box']=[796,912,1212,1400]
    if x['id']=='coast': x['text']=x['text'].replace('the shallows in front of them are water.','the shallows in front of the north, east and west beaches are water.')
    if x['id']=='isles': x['text']+=' Nobody reaches them, so their lines are lighter.'
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The southern beach is one floor now: floor-24 takes in the strait and the far piece, and floor-35 is gone. No line crosses the way. wall-51 is now the west shore (986,1324 to 986,1364) and wall-52 the east shore (1094,1324 to 1094,1364), both joined to wall-59 and wall-60. The heights agree: -0.4 yalm across the strait, and about -2.6 or lower from x 976 and x 1104 outward.","changed":["floor-24","floor-35","wall-51","wall-52","wall-t0896f"]},
{"id":"F004","reply":"fixed","text":"All ten isle lines have data-unreached=\"1\"; their shapes are the same.","changed":["wall-%d"%k for k in range(61,71)]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Report, map 44/2, round r0\n\nFirst drawing. There were no remarks and no findings.\n','''# Report, map 44/2, round r1

**This round**
- F001, fixed: the southern beach is one floor, with the shallows people wade through under it. Its shore lines stand at the two deep bays.
- F004, fixed: the ten isles have lighter lines, as nobody reaches them.
- Nothing else in the drawing changed. The brief changed only by listing the notes of the last round.
''')
r=r.replace('- Four beaches, the far southern piece of the south beach, and 13','- Four beaches and 13').replace('- The southern strait has lighter shore lines, because people wade across it.\n','- The southern beach is floor over the shallows, though the walkable data has a gap there.\n').replace('The shore of the north, east and west beaches has','The shore of the beaches has')
open('out/report.md','w').write(r)
