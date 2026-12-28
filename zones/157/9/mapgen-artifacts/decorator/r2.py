import json,re
p='scratch/draw.py'; s=open(p).read()
s=s.replace('c=1016','c=1024',1); s=re.sub(r"nw\.append\(.*\n",'',s); open(p,'w').write(s)
exec(s)
json.dump({"labels":[{"id":"floor.ninth","type":"place","anchor":{"map":[1024,417]},"label":{"text":"Ninth Floor","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1024, 417) as ~Ninth Floor~, under the title"}],"units":"px"},open('out/labels.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='tower-outline':
        e['text']="The faint scalloped line round the floor is the outline of the whole tower, as the game map draws it. The data has no wall there. Its shape follows the game map, made even on all four sides; its middle is that of the hall, (1024, 1024), as on 157/4, 157/5 and 157/8 (F005). The game map prints it about 8 px farther northwest. It has half opacity because nobody gets there."
h=[e for e in h if e['id']!='no-labels']+[{"id":"one-label","for":["reviewer"],"text":"Ninth Floor is the only label on purpose: the game map prints no other name, the map has no exits, and a passage gets no name (E-04)."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
 {"id":"F003","reply":"fixed","text":"Added the label Ninth Floor, type place, centred at (1024, 417), without the tildes.","changed":["floor.ninth"]},
 {"id":"F005","reply":"fixed","text":"Moved the outline 8 px east and 8 px south; its middle is now (1024, 1024). The shift of the game map had been applied: the game map itself prints the outline off the middle of the hall. The place on the other maps is the better one.","changed":["tower.outline"]},
 {"id":"F006","reply":"fixed","text":"Took out the ring. The outline of the platform and the treads on the way up stay.","changed":["warp-pad.ring"]}],open('out/replies.json','w'),indent=1)
r='out/report.md'; t=open(r).read()
def sub(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
sub(', and a thin ring inside the pad for the ornament on it. The ring is not on the game map.','.')
sub('- Labels: the game map names no place on this floor, and there are no exits. "Ninth Floor" stands under the title there; nothing here shows it.\n','- Labels other than Ninth Floor: the game map names no place on this floor, and there are no exits.\n')
sub('- The tower outline has nothing in the data to check it against. It is about 8 px off the middle of the hall, as on the game map.\n','')
sub('- Whether the map should say "Ninth Floor" anywhere, for example with the title.\n','')
t+='''
## Round r2

- F003: the label Ninth Floor stands at (1024, 417), as on 157/5 and 157/7.
- F005: the outline of the tower has its middle at (1024, 1024) now, as on the other maps. The game map prints it about 8 px farther northwest.
- F006: the ring inside the warp pad is gone.
- The pillar in the hall has bowed sides now (F004); nothing of mine touches it.
'''
open(r,'w').write(t)
