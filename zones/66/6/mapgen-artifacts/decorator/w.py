import json
t="I checked each trunk in 3D. All four are big conifers, and there is a fifth of the same kind at (1091, 1014). Each now has a conifer at 90 % of its size (L-07). At their true foot four of them would cover a wall, ledge or the north tunnel's mouth, so those stand a little off: tree-1 23 px, tree-2 14 px, tree-3 30 px, tree-4 14 px. tree-5 stands at its trunk. All keep about 3 px or more from every line. I have only this map in my folder and could not lay it beside 66/9."
json.dump([{"id":"F002","reply":"fixed","text":t,"changed":[f"tree-{i}" for i in range(1,6)]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='nothing-to-draw':
        e['id']='trees-only'
        e['text']="The only decor is the five conifers, and labels.json is empty on purpose. The game map draws only the outline of the halls and tunnels: no water, landmark, gold building or wood, and no name except the title, which mapgen adds. The brief lists no exit, so there is no exit label; passages to other maps get no name (E-04)."
    if e['id']=='trees-left-out':
        e['id']='trees-moved'
        e['text']="The conifers tree-1 to tree-5 mark real trunks at (905, 1090), (1004, 895), (1091, 1014), (1169, 972) and (1152, 1038) px. Four of them stand 14 to 30 px from their trunk on purpose, tree-3 the farthest, as at the trunk they would cover walls, ledges or the mouth of the north tunnel. The size is 90 %. The thin young trees in the halls are left out."
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator's report, map 66/6, r1

## Findings

- **F002, fixed.** A conifer now stands for each big tree of the halls: one in the south-west hall, one in the north hall, three in the east hall. The finding lists four; the fifth, at (1091, 1014), is of the same kind. They are at 90 % of their size. Four stand 14 to 30 px from their trunk, so that they cover no wall, ledge or tunnel mouth.

## The rest

The new footbridges and ledges in the floorplan touch nothing of mine. There are still no labels: the game map prints no names and the brief lists no exits. Stairs, one-way arrows, the kettle and the thin young trees are left out.

## Unsure of

- tree-3 stands farthest from its trunk, 30 px; the hall is too narrow there for less.
- I cannot see 66/9 from here, so I could not compare the size of its trees.
- Whether people can step off the terrace ledges in the game, and whether that should be shown.
""")
