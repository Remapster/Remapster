import json
W=lambda p,o:open(p,'w').write(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
ids=[f'tree.{n}' for n in range(1,7)]
W('out/replies.json',[{"id":"F002","reply":"fixed","text":"All six trees are now rm-tree-bare-3, at 92 to 107 % of its own size, tree.2 and tree.5 mirrored. Feet: tree.1 (974, 674), tree.2 (1006, 667), tree.3 (805, 894), tree.4 (1310, 842), tree.5 (1352, 877), tree.6 (1327, 899). tree.3 went 8 px west and 6 px down, so its crown is clear of rock.4 and rock.5. The top of tree.4 is at about y 766, some 11 px below road.east. tree.4 went 2 px west and tree.5 12 px east to make room for tree.6, which now stands where the game map has it. In the preview no tree touches a road, a rock, a wall or another tree. Hills, rocks and roads are unchanged.","changed":ids}])
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='trees-from-the-game-map':
        e['applies_to']['box']=[785,578,1375,902]
        e['text']="The six bare trees stand where the game map draws them, up to about 10 px aside to keep clear of the roads, the rocks and each other. The texture map has its trees in other places, and more of them; the game map does not draw those, so they are left out (L-07)."
W('out/handoff.json',h)
s=open('out/report.md').read()
def r(a,b):
    global s
    assert a in s; s=s.replace(a,b)
r("No remarks and no findings were open.","This round changed only the six trees. There were no remarks.\n\n## Findings\n- **F002**, fixed: the six trees are now the bare tree with a straight trunk (`tree-bare-3`), as the regeneration ticket asks. Their feet moved by up to 15 px, so that the taller crowns keep clear of the roads, the rocks and each other. The ticket's part about burrow hills is for map 105, not this one.")
r("- **Trees**: six, in the three places where the game map draws them.","- **Trees**: six bare trees, in the three places where the game map draws them.")
r("I followed the game map.","I followed the game map.\n- All six trees are the same stencil, since only `tree-bare-3` has the straight trunk of the game map. They differ in size, and two are mirrored.")
open('out/report.md','w').write(s)
