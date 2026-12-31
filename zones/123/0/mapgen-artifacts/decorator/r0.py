import json
p='out/decor.svg';s=open(p).read()
a='x="953.65" y="1282" width="41.4" height="43.2"'
assert a in s
s=s.replace(a,'x="960.65" y="1283.5" width="41.4" height="43.2" transform="translate(1960 0) scale(-1 1)"')
open(p,'w').write(s)
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='hidden-valley':
        l['anchor']={'map':[760,1410]};l['label']['offset']=[-228,170];l['leader']['points']=[[0,170]]
        l['note']='gamemap: printed at (391, 1580); the leader goes up at x 760, clear of the pool, so that the wood south of the valley has room (F006)'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='exit-labels-moved':
        e['text']=("The four ways to Yhoator Jungle end at signs that mapgen makes (E-12), so no name, leader or arrow of ours stands there. "
        "The two hand-drawn arrows are gone from decor.svg. The two Yhoator Jungle labels stay in labels.json, as mapgen needs them; the decorator's preview still shows them with their own arrows and shows no sign. "
        "Ifrit's Cauldron and Sea Serpent Grotto are exits the game map does not name. Ifrit's Cauldron turns east, because Mount Yuhtunga stands north of it.")
    if e['id']=='woods-tree-jungle':
        e['text']=("All 14 woods are filled with tree-jungle, as the remark jungle-trees asks. Their outlines are unchanged. "
        "The strip between the maze and the outpost valley, about (958, 1300), is too narrow for a wood: two single tree-jungle stencils at 0.9 of their size stand there, as on the game map, in place of the empty outline wood.maze-gap (F008). "
        "South of Hidden Valley the covered ways leave bare strips, most of all between the leader at x 760 and the covered way at x 777. "
        "The small wood between the two western streams, about (575, 1385), has room for one tree only, as the covered way to Sea Serpent Grotto runs through it.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
