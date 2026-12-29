import json,re
ch=re.findall(r'^\s+(?:added|changed|removed)\s+(\S+)',open('scratch/diff.txt').read(),re.M)
json.dump([
{"id":"F002","reply":"fixed","text":"Each doorway between a corridor and a room, and between two corridors, is now a neck 6 px long and 8 px wide: the corridor has its own end wall, and the two sides of the opening run to the wall of the room. At (1024, 1088) the room ends at y 1085 and the corridor begins at y 1091. The floor follows the walls. 28 doorways changed; the two between rooms side by side were necks already. I cannot see 76/2, 76/3 and 76/5 from here, so I went by the finding's measures and this map's data.","changed":[i for i in ch if i not in('wall-t03769','wall-tae9c4')]},
{"id":"F001","reply":"fixed","text":"wall-t03769 is now the whole outline of the centre hall, from (1020, 1085) round to (1028, 1085), open only at the south doorway. wall-tae9c4 is out.","changed":["wall-t03769","wall-tae9c4"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='joined-doorways':
        e.update(id='doorway-necks',text="Every doorway is a neck 6 px long and 8 px wide, as in the data and as F002 asks. The walls on its two sides leave a narrow strip of land between a corridor and the next hall; that is meant.")
    if e['id']=='platform-centre':
        e['text']="A low platform with a blue round surface in the middle of the hall, about 1 yalm over the floor, with a sloping way up at its south side. It is walkable floor without a ledge, and the game map draws nothing there."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('cartographer, r0\n\nThere were no remarks and no findings.','''cartographer, r1

**This round**
- F002, fixed: 28 doorways are now necks, 6 px long and 8 px wide, with an end wall on the corridor and the two sides drawn between. The two doorways between rooms side by side were necks already. The floor follows.
- F001, fixed: the centre hall has one outline, wall-t03769. wall-tae9c4 is out.
- There are no remarks. The brief changed only by my own handoff entries.''')
a=r.index('- Corridors run up'); b=r.index('- Every doorway'); r=r[:a]+'- Each neck is 6 px long everywhere. The traced ends of the corridors lie 5 px from the hall or less, and ragged; I moved them by about 1 px so that all doorways are alike.\n'+r[b:]
a=r.index('- `doors` says'); b=r.index('- `drops`'); r=r[:a]+'- `doors` finds both doors open.\n'+r[b:]
a=r.index('- The pairs of walls'); b=r.index('- The centre platform'); r=r[:a]+'- I could not compare the necks with 76/2, 76/3 and 76/5, as this folder has only this map.\n- With the necks, two walls stand 6 px apart at every doorway, true to the data. At normal size they read as a dark band beside the opening.\n'+r[b:]
open('out/report.md','w').write(r)
