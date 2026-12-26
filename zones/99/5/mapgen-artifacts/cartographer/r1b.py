import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairway-end':
        e['meant']=True
        e['text']="The way beyond the passage at (992, 1088) runs on north, 16 yalms down, under the gallery and its closed corner tower. Its two dashed sides cross the gallery's floor for 34 px past the passage on purpose, to show that it does not end at the wall (F002). The gallery's floor is whole there and people walk over it; the two are not joined. compose makes no fade at the open end of this way, so the dashes stop at y 1054 at full strength."
        e['applies_to']={"box":[983,1050,1009,1092]}
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"partly","text":"The way now goes on north under the gallery for 34 px past the passage, with both sides dashed from the stairway without a break, so it is seen to run on below the wall. Its floor takes the colour of what lies over it, so no patch shows on the gallery. Not done: the fade at the end. compose gives this way neither sides nor a fade, whatever class or shape I tried for its floor and sides, so I drew the sides myself and they stop at y 1054 without fading. The fade is for compose.","changed":["floor-8","floor-9","wall-7","wall-8"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index('- The way past the passage at (992, 1088)')
r=r[:i].rstrip()+"\n"
r+='''
## Round r1

- **F002, partly done.** The way past the passage at (992, 1088) now runs on 34 px north under the gallery, with dashed sides. It no longer stops at the gallery's wall.
- **Not done:** the sides do not fade at the end. compose makes no sides and no fade for this way; I tried other classes and shapes for it, without effect. I drew the sides myself, and the fade is left for compose.
- Unsure of: the new dashes cross the dashed wall of the west passage at about (992, 1061). Both ways lie under the gallery there, at different heights.
'''
open(p.replace('handoff.json','report.md'),'w').write(r)
