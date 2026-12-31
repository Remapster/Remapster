import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ice-cracks':
        e['id']='small-hollows-out'
        e['text']="The eight small hollows in the two low western fields (wall-25 to wall-32) are left out on purpose, by remark small-hollows-out. The floor runs on over them. They are not missing: draw nothing there. The eleven round holes of the ice tunnels stay."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F010","reply":"fixed","text":"Settled in another way than the finding asks: the eight cracks are taken out, not widened. Remark small-hollows-out (2026-12-31, Akaden's decision) is newer than the finding and says that they are not drawn. Their lines and pit marks are gone, and floor-5 and floor-6 run on over each place without a hole.","changed":["wall-%d"%i for i in range(25,33)]+["floor-5","floor-6"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
a=s.index('## This round'); b=s.index('## What the drawing holds')
s=s[:a]+'''## This round

- small-hollows-out: done. The eight small hollows, wall-25 to wall-32, are out, with their pit marks and their holes in floor-5 and floor-6. The floor runs on over all eight places. The eleven round holes, wall-14 to wall-24, are as they were.
- F010 asked for the same eight to be drawn 12 px wide. The remark is newer and goes before it, so they are out and not wider.
- ridge-tunnels-full: done in the run of 2026-12-30, and it still holds: no line has `data-unreached`.
- The handoff entry on the ice cracks now says that the hollows are left out on purpose.

Nothing else changed in the drawing.

'''+s[b:]
def r(x,y):
    global s
    assert s.count(x)==1,x; s=s.replace(x,y)
r("- Eleven holes that drop into the tunnels, and eight cracks in the ice as pits.","- Eleven holes that drop into the tunnels.")
a=s.index('## Checks'); b=s.index('## Unsure')
s=s[:a]+'''## Checks

I compared both western fields before and after, and looked at the whole preview. `svgq.py finish` lists the same loose ends, cut-off spots, doors and drops for the old and the new drawing. I did not go through them again one by one.

'''+s[b:]
open(p,'w').write(s)
