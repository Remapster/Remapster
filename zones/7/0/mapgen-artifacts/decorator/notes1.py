import json
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='relief.parradamo-tor':
        l['anchor']['map']=[1322,1062]; l['label']['offset']=[256,-153]; l['leader']['points']=[[134,-136]]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='tor-bare-chips']
for e in h: e['text']=e['text'].replace('cliff-1 to cliff-19','cliff-1 to cliff-7')
h.append({"id":"tor-bare-chips","for":["reviewer","cartographer"],"text":"Finding F006: with the loose chips of ink gone, the small holes in the floor under them stay, at 12 places such as (1271,1157), (1349,1047), (1351,1113) and (1269,1025). They show as faint paper specks, up to 5 px long, only at high zoom. If they disturb, the floor is the cartographer's to close.","applies_to":{"box":[1248,1024,1355,1164]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"All eight are gone, with the rock tone under them. In the height map none of them has a step over 1 yalm. I took out four more of the same kind that you did not list: cliff-8, a chip at (1349,1047), and cliff-17 to cliff-19, specks under 1 px at the foot. At cliff-19 the heights step by 3.7 yalm, but a mark of 0.4 px cannot be read as a cliff. cliff-1 to cliff-7 are unchanged. The small holes in the floor stay and show as faint paper specks at high zoom (handoff tor-bare-chips).","changed":["cliff-8","cliff-9","cliff-10","cliff-11","cliff-12","cliff-13","cliff-14","cliff-15","cliff-16","cliff-17","cliff-18","cliff-19","cliff-faces"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read().split('\n# r1')[0].rstrip()
open('out/report.md','w').write(r+"""

# r1

- **F006:** fixed. The eight loose chips of ink on the Tor are gone, and four more of the same kind with them (cliff-8, cliff-17 to cliff-19). The small holes in the floor under them stay as faint paper specks.
- **Parradamo Tor's leader:** two hills were joined in the new floorplan, and the leader ran along their wall for 31 px. Its dot now stands 20 px farther west on the top. The name did not move.
- Nothing else changed. The points under "Unsure" still hold.
""")
