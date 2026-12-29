import json,re
def one(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
s=open('out/drawing.svg').read()
s=one(s,'L1297,887 L1297,905"/>','L1297,887"/>')
s,n=re.subn(r'(<path id="floor-2"[^>]*/>\n)',r'\1<path id="floor-3" class="rm-f-floor_built" data-layer="context" d="M1297,887 L1333,887 L1333,905 L1297,905 Z"/>\n',s); assert n==1
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='east-passage':
        x.pop('meant',None)
        x['text']="The east corridor from the hall at I-7 is open at its end, as a passage to 275/0 (F002, which goes before F001). The patterned slab at about x 1297 is taken as a door that fills nearly the whole width, so the opening is as wide as the corridor, 18 px. In 3D no floor shows right behind the slab, and the brief does not list it under its doors."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"Opened the end of the corridor at x 1297 and put back a short way past it in context, 36 px long (floor-3); the end wall is gone from wall-tbf6e9. The slab fills about 16 of the corridor's 18 px, so the opening has the corridor's full width. This undoes F001. In this folder I can see that the slab is a separate piece of 275/0 standing in the corridor's frame, with no floor right behind it; that it is the same door as on 275/5, 275/9 and 275/14, and that those are drawn open, I take from the finding: passages.json and those maps are not in my folder.","changed":["floor-3","wall-tbf6e9"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=one(r,"275/13, r1","275/13, r2")
r=one(r,"r0 was the first drawing. In r1, F001 is fixed: the east corridor from the hall at I-7 ends at a wall at x 1297, and the way past it is gone. There are no remarks.",
"r0 was the first drawing. In r1 the east corridor from the hall at I-7 was closed at x 1297 for F001. In r2 it is open again for F002, which takes the slab at its end for a door, with a short way past it. There are no remarks.")
r=one(r,"five of the six passages the brief lists, in `context`; the sixth, to 275/0, is a dead end (F001). Two of the five are","the six passages the brief lists, in `context`. Two of the six are")
r=one(r,"## Unsure\n","## Unsure\n- The east passage (1296, 896): F001 and F002 read the slab at its end in opposite ways. It is drawn open, as the brief, the surveyor and F002 say. In 3D no floor shows right behind it, and the comparison with 275/5, 275/9 and 275/14 could not be checked from this folder.\n")
open('out/report.md','w').write(r)
