import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h=[e for e in h if e['id'] not in('neck-drops','northeast-land')]
h+=[{"id":"neck-drops","for":["decorator","reviewer"],"applies_to":{"box":[1200,688,1292,1105]},
"text":"Two ledges run from wall to wall on purpose (remark neck-steps): ledge-21 in J-5 and ledge-22 in J-9. People can only drop down there, about 2 yalms, and not get back up (W-05), so each needs a red one-way arrow (E-09), a small one as the necks are narrow. J-5: across the edge at about 1285,704, pointing west, from the northeast land down to the neck. J-9: across the edge at about 1217,1091, pointing south, from the reef in the north down to the ground towards 54/10."},
{"id":"northeast-land","for":["editor","decorator","reviewer"],"meant":True,"applies_to":{"box":[1222,518,1410,716]},
"text":"With ledge-21 the northeast land (J-4 to K-5) has no drawn way in, only the drop out of it. The data calls it out of reach too, but the game map gives it its floor colour. Only one of the two signs of F-03 holds, so an editor decides; until then its lines keep their full strength. Question for the editor: can people get onto it, for instance by a jump from the wreck of map 54/10, whose end lies close to its southeast shore at about 1395,700? If nobody can, its lines should be pale."}]
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p,encoding='utf-8').read()
i=s.index('## How it was drawn'); t=s[i:]
t=t.replace("## Unsure\n","""## Unsure

- The northeast land (J-4 to K-5) now has no drawn way in. The data calls it out of reach, the game map draws it as floor. I kept its lines at full strength; an editor has to decide whether they should be pale (F-03). The wreck of map 54/10 ends close to its southeast shore, at about 1395,700; I cannot tell whether people can jump across from it.
- On that same land the data has two more drops, of 2 and 3 yalms, at about 1301,571, where planks lie between its northwest arm and the rest. They are not drawn and nobody has tried them in the game.""",1)
assert 'J-4 to K-5' in t
t=t.replace("- These edits","- Earlier edits")
s="""# Cartographer, 54/11 Arrapago Reef, round r0 of the regeneration run

No findings were open. One remark was new: **neck-steps**, done.

- J-5: `ledge-21` runs from wall-t13adb at 1281,692 to wall-tf47cf at 1285,714, by the points of the remark.
- J-9: `ledge-22` runs from wall-12 at 1207,1098 to wall-t9603a at 1228,1091, by the points of the remark.
- The height map and the drops in the data agree with both lines: the ground falls by about 2 yalms, to the west in J-5 and to the south in J-9. The handoff asks the decorator for a one-way arrow at each.
- Nothing else in the drawing changed. What follows is from the last run, with new points under Unsure.

"""+t
open(p,'w',encoding='utf-8').write(s)
