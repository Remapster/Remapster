import json
p='out/handoff.json';H=json.load(open(p));by={h['id']:h for h in H}
e=by['eldieme-labels'];e['id']='necropolis-signs'
e['text']="By the remark necropolis-hills the mounds' doors are the signs of the seven ways into The Eldieme Necropolis [S], with the island's exit as the eighth. The six exit labels of these eight ways stay in labels.json as they were, with their leaders, and are not to be shown on the finished map. The preview in this sandbox still draws them, without numbers over the doors and without the box, so the signs could not be checked here: look at them in the finished map. What svgq.py labels and leaders report about z2ci, z2ce, z2ca, z2cc, z2c6 and z2ck concerns only these labels. The small arrow at the far side of the mound in H-7 (z2cc) is out of decor.svg; the island's arrow (z2c8) stays."
by['trees-moved'].update(id='trees-bare-feet',text="By the remark trees-bare the last three leafy trees are bare now: tree.1 (F-5, 66 px), tree.3 (F-6, 60 px), tree.7 (J-6, 62 px). tree.3 and tree.7 keep their feet. The foot of tree.1 went 3 px east, to (849,692), as its lowest twig touched the end of the ramp wall at (827,650). These three stand a little off the original's places because of this zone's new fort walls.")
by['coveffe-close'].update(applies_to={'box':[742,961,850,1029]},text="Coveffe Barrows stands about 15 px further west by the remark necropolis-hills, already so on master, clear of the entrance at (874,1027). There its box touches the soft edge of the road, and is 0.8 px from the free wall wall-136 and about 2 px from the feet of tree.4 and tree.5. In the preview no letter touches a wall or a tree. Left where it is.")
H.insert(2,{"id":"z2ci-leader-not-redrawn","for":["reviewer"],"applies_to":{"box":[700,425,835,690]},"text":"The remark z2ci-leader-slanted asks for a slanted leader at the mound in F-5. The editors' later remark necropolis-hills says no leader and no name there, and that the exit labels stay as they are. An editor's remark goes before Bev's, so the leader is not redrawn. If the finished map does show this label, the slanted line is still wanted."})
H.insert(3,{"id":"j7-number-under-wall","for":["reviewer"],"applies_to":{"box":[1140,795,1195,840]},"text":"Check the number over the door at (1160,835): the fort wall at y 799 runs only about 17 px above the top of the door, so a number of usual size may touch it. The door stands at its px by the remark necropolis-hills, so the decorator cannot make room."})
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, 84/0 Batallia Downs [S], round r0 (regeneration)

## Remarks

- **necropolis-hills, done:** all fifteen hills and doors were in the file from master. I compared each with the remark: px, direction, size and order all match. I took out the last small arrow at the far side of a mound (z2cc, H-7). The island keeps its arrow. Coveffe Barrows already stood about 15 px further west. The exit labels stay in the file as they were.
- **trees-bare, done:** the last three leafy trees (F-5, F-6, J-6) are bare trees of 60 to 66 px. The other eight were bare already. The feet stay, but for the tree in F-5: 3 px east, off the end of a ramp wall. The Aged Arbor is unchanged.
- **z2ci-leader-slanted, not done:** the editors' later remark necropolis-hills wants no leader and no name at the mounds, and goes before it.

## Reasons of the ticket

- **Second line with the map's number (#92):** only names of The Eldieme Necropolis [S] have one here, and the finished map shows none of these. No name was moved. The names to Jugner Forest [S], Beaucedine Glacier [S] and Rolanberry Fields [S] have no second line.
- **Entrance signs (#910):** the doors of the mounds are the signs. They stand at their px.

## Unsure of

- The preview here draws no signs: it still shows the necropolis names and leaders, and no numbers or box. The signs have to be looked at in the finished map.
- The number over the door in I-6, at (1160,835), may touch the fort wall about 17 px above that door.
- Coveffe Barrows touches the soft edge of the road and is close to a free wall and two trees. No letter touches a wall or a tree.
""")
