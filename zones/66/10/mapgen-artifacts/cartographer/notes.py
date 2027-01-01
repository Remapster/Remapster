import json
h=json.load(open('out/handoff.json'))
old=" The corner steps run on under the log bridges into small gullies at the wall, and nobody can climb out of them."
n=0
for e in h:
    if old in e['text']:
        n+=1; e['text']=e['text'].replace(old," The corner steps run on under the log bridges into small gullies at the wall; the ledge line closes them at the bridge (F005), and nobody can climb out of them.")
    if e['id']=='log-bridges':
        e['text']="37 short log bridges carry the ledge walk over the gullies at the hall corners (F001). They are built floor on floor-L1. The ledge line of the hall runs solid along each bridge's inner edge (F005). The side towards the wall has no line on purpose, so that the ledge walk stays open, and the last 3 to 4 px of each gully between bridge and wall are left out. The two short faint lines across each bridge are the gully's sides under it (F-07)."
print(n)
json.dump(h,open('out/handoff.json','w'),indent=2)
c=json.load(open('scratch/changed.json'))
f=json.load(open('findings.json')); f=f if isinstance(f,list) else f['findings']
ids=next(x for x in f if x['id']=='F005')['ids']
json.dump([{"id":"F005","reply":"fixed","text":"The ledge line now runs solid along the inner edge of all 37 log bridges: at each one I drew one of the two ledges on to the end of the other, such as ledge-t3a2ac from (876,796) to (883,796). The 56 stubs between bridge and wall are gone, so the ledge walk is open along the wall. No other ledge or wall changed; the faint lines under the bridges and the gap without a log at (1074,1118) are as they were. I looked at all 37 in the preview.","changed":c+ids}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('# Report'); b=r.index('## Drawn')
r="""# Report, map 66/10, regeneration run, round r0

## This round
- F005, fixed: the ledge line runs solid along the inner edge of all 37 log bridges, and the 56 short stubs between the bridges and the walls are gone. 33 ledges were drawn on by one bridge gap of 7 px each, some at both ends. No other line or floor changed.
- The one-way arrow at J-9 (the ticket's second fault) is the decorator's. I left the cave and its bank there as they are.

"""+r[b:]
o="- The logs have no edge lines, as F001 describes them. I could not compare with 66/4 itself.\n"
assert o in r
r=r.replace(o,"- The bridges have a line on the hall's side only, as F005 asks. I could not compare with 66/4 itself, as its files are not in my folder.\n")
open('out/report.md','w').write(r)
