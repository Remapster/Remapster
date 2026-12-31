import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='j7-number-under-wall']
for e in h:
    if e['id']=='maw-name-added': e['text']=e['text'].replace('New in this round: the','The').replace(', taken over',' is taken over',1)
h.append({"id":"plateau-drop-arrows","for":["reviewer"],"text":"By the remark plateau-drop-arrows three red one-way arrows cross the ledge round the north-west plateau, from the plateau down to the plain: at (815,660) pointing east and at (783,724) pointing south-east, both at K 0.4, and at (749,751) pointing south-east at K 0.32. The third is smaller because at 0.4 its tip lay on the end of the ruin wall at (757,763). Its head still lies over the bare end of the ledge at (754,755), because the place is given.","applies_to":{"box":[730,640,840,775]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, 84/0 Batallia Downs [S], round r0 (regeneration)

## Remarks

- **plateau-drop-arrows, done (new):** three red one-way arrows cross the ledge round the north-west plateau, down to the plain: at (815,660) pointing east, at (783,724) and (749,751) pointing south-east. The first two have K 0.4. The third has K 0.32: at 0.4 its tip lay on the end of the ruin wall at (757,763). No arrow of the original was in the file, so none is doubled.
- **necropolis-hills, still done:** all fifteen hills and doors match the remark in px, direction, size and order, checked again by script. Nothing changed.
- **trees-bare, still done:** all eleven trees are bare. The Aged Arbor is unchanged.
- **z2ci-leader-slanted, not done:** the editors' remark necropolis-hills wants no leader and no name at the mounds, and goes before it.

Nothing else was changed: the labels are as they came. The handoff entry about the number over the door in I-6 is out, as that number has been moved (F005).

## Unsure of

- The third arrow stands in a tight corner. Its head lies over the bare end of the ledge at (754,755), and its tip is only a few px from the ruin wall.
- The preview here draws no signs: it still shows the necropolis names and leaders. The signs have to be looked at in the finished map.
- In the preview the maw's name Batallia Downs overlaps the necropolis name of z2ce, which the finished map does not show, so it was left there.
- Coveffe Barrows touches the soft edge of the road and is close to a free wall and two trees. No letter touches a wall or a tree.
''')
