import re,json
R='./'
s=open(R+'out/decor.svg').read()
pond=re.search(r'id="wall-t072eb"[^>]* d="([^"]*)"',open(R+'drawing.svg').read())[1]
print(pond)
for i,d in(('water.pond',pond),('water.river',open(R+'scratch/river.d').read())):
    s,n=re.subn(rf'(<path id="{i}"[^>]* d=")[^"]*',lambda m:m[1]+d,s);assert n==1
open(R+'out/decor.svg','w').write(s)
h=json.load(open(R+'out/handoff.json'))
for x in h:
    if x['id']=='long-leaders':
        x['id']='long-leader-abbey'
        x['text']="The leader of Bellenorgue Abbey crosses more than one wall, against the leader rule. The label stands where the game map prints it, and the game map's own leader crosses the same ways. labelspot finds no clear spot within 320 px."
        x['applies_to']={'box':[1048,1070,1369,1567]}
h.append({"id":"finger-label-near","for":["reviewer"],"text":"Devil's Finger stands in two lines in the block east of the pond, not where the game map prints it, near (1790, 1066): from there its leader crossed two walls. This is what F003 asks for.","applies_to":{"box":[1254,973,1477,1046]}})
json.dump(h,open(R+'out/handoff.json','w'),indent=1)
l=json.load(open(R+'out/labels.json'))
for x in l['labels']:
    if x['id']=='place.devils_finger': x['note']="gamemap: printed at (1790, 1066); moved near and wrapped, because the leader from there crossed two walls (F003)"
json.dump(l,open(R+'out/labels.json','w'),indent=2)
json.dump([{"id":"F003","reply":"fixed","text":"The label now stands in the empty block east of the pond, in two lines, at the offset you named. Its leader is 126 px long, crosses only wall-t3c099, once, and runs along no line.","changed":["place.devils_finger"]}],open(R+'out/replies.json','w'),indent=1)
r=open(R+'out/report.md').read()
r=r.replace("- `leaders`: both leaders are still reported, for crossing more than one wall; Devil's Finger also for running along one for 17 px. See long-leaders in the handoff.","- `leaders`: Devil's Finger keeps the rules. Bellenorgue Abbey is still reported, for crossing more than one wall. See long-leader-abbey in the handoff.")
r=re.sub(r"- The two long leaders\..*","- The long leader of Bellenorgue Abbey (long-leader-abbey).",r)
r=r.replace('# Decorator, map 85/1 (Lavaule [S]), r0\n\nNo feedback and no findings were open.','''# Decorator, map 85/1 (Lavaule [S])

## Round r2
- F003: fixed. Devil's Finger stands nearer, in two lines, with a short leader over one wall.
- The floorplan changed: the river's west end is open and the land in the pond has a blunt end. The river and the pond follow the new shores.

No feedback was open. The rest holds from r0.''')
open(R+'out/report.md','w').write(r)
