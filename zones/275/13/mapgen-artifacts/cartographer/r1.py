import json
def sub(p,*r):
    s=open(p).read()
    for a,b in r:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
import re
s=open('out/drawing.svg').read()
s,n=re.subn(r'<path id="floor-3"[^>]*/>\n','',s); assert n==1
a='L1170,860 L1197,887 L1297,887"'; assert s.count(a)==1
s=s.replace(a,a[:-1]+' L1297,905"'); open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='east-passage':
        x['for']=['decorator','reviewer']
        x['text']="The east corridor from the hall at I-7 is a dead end: a slab fills it at about x 1297 and 275/0 has no floor behind it. The end wall is meant (F001), though the brief lists a passage to 275/0 there and svgq reach may report it as shut. Put no name or link to another map here."
        x['meant']=True
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Checked in 3D with --of 0 from (1330, 840): only the slab and its sill are there, no floor. Took out floor-3 and closed the end with a straight built wall from (1297, 887) to (1297, 905), as part of wall-tbf6e9, ending on wall-t24bc3. The ways past the doors are unchanged.","changed":["floor-3","wall-tbf6e9"]}],open('out/replies.json','w'),indent=1)
sub('out/report.md',("275/13, r0","275/13, r1"),
("First drawing. There were no remarks and no findings to answer.","r0 was the first drawing. In r1, F001 is fixed: the east corridor from the hall at I-7 ends at a wall at x 1297, and the way past it is gone. There are no remarks."),
("the six passages the brief lists, in `context`. Two of the six are","five of the six passages the brief lists, in `context`; the sixth, to 275/0, is a dead end (F001). Two of the five are"),
("- The east passage (1296, 896): in 3D a slab stands across its end and no floor shows right behind it. It is drawn open, as the brief and the surveyor say.\n",""))
