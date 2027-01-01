import json
p='out/labels.json'; d=json.load(open(p))
l=d['labels'][1]; assert l['id'].endswith('z4fa')
l['anchor']['map']=[1408,1216]; l['arrow']['angle']=90; l['label']['offset']=[0,158]
l['note']="exits: Den of Rancor (160); the game map does not show this way. The arrow starts in the open south end of the drawn cave and points south, as the cave does there; the name is centred under it, below the grid line y 1344."
json.dump(d,open(p,'w'),indent=2)
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='exit-arrows-moved':
        e['text']=e['text'].replace("that of Den of Rancor (1409, 1214) as before.","that of Den of Rancor (1408, 1216), in the cave's open south end. Its arrow points straight south, as the cave does there, not at the zone line's 112.8 degrees.")
        assert '1408, 1216' in e['text']
json.dump(d,open(p,'w'),indent=2)
p='out/report.md'; s=open(p).read()
s+="""
# Round r1

No findings for the decorator. The cartographer opened the end of the cave to Den of Rancor to the south (F004). Its arrow now starts in that opening, at (1408, 1216), and points straight south; the name is centred under it. Water, stairs and the other exit are unchanged, as the drawing did not change there.
"""
open(p,'w').write(s)
