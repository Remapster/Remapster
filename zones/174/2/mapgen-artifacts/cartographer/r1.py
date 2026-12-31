import re,json
from shapely.geometry import Polygon
s=open('out/drawing.svg').read()
p=[(1390,986),(1397,986),(1402,991),(1402,997),(1397,1004),(1390,1004),(1387,999),(1388,990)]
area=lambda r:sum(x*v-u*y for (x,y),(u,v) in zip(r,r[1:]+r[:1]))/2
D=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)+' Z'
m=re.search(r'(id="floor-1"[^>]* d=")([^"]*)"',s)
R=[[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',x)] for x in m[2].split('Z') if x.strip()]
assert len(R)==16 and Polygon(R[0]).contains(Polygon(p))
if area(p)*area(R[-1])<0: p=p[::-1]
s=s[:m.end(2)]+' '+D(p)+s[m.end(2):]
assert 'id="wall-12"' not in s
k=s.index('</g>',s.index('id="low-caves"'))
s=s[:k]+f'<path id="wall-12" class="rm-s-wall" data-layer="walls" d="{D(p)}"/>\n'+s[k:]
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
def rep(e,a,b): assert a in e['text'],a; e['text']=e['text'].replace(a,b)
for e in h:
    if e['id']=='free-rocks':
        rep(e,'Eleven rocks stand free on the sand','Twelve rocks stand free'); rep(e,'wall-1 to wall-11','wall-1 to wall-12')
        rep(e,' This replaces',' The twelfth is the block in the low cave at (1394, 995); the wide skirt of rock round its foot stays floor (F003). This replaces')
    if e['id']=='small-rocks-left-out':
        e['text']=e['text'][:e['text'].index(' The mound at (1393, 992)')]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"You are right: the height map has the face of about 3 yalm on the south side and a rise of 1.4 yalm within 4 px on the west side. wall-12 goes round the block as one closed natural line, by the points you gave, and the floor has a hole there. The skirt of rock round its foot stays floor, and the line has no mark. The handoffs free-rocks and small-rocks-left-out are corrected.","changed":["wall-12","floor-1"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
def rr(a,b):
    global r
    assert a in r,a; r=r.replace(a,b)
rr('round r0 of the run for #756\n','round r1 of the run for #756\n\n## Changed in r1\n\n- **F003**, fixed: the block of rock in the low cave, at (1394, 995), has a closed outline with bare paper inside (wall-12). In r0 I took it for a mound people might walk onto from the west; that side is too steep.\n')
rr('## Changed in this round','## Changed in r0')
i=r.index('- The mound at (1393, 992)'); r=r[:i]+r[r.index('\n',i)+1:]
open('out/report.md','w').write(r)
