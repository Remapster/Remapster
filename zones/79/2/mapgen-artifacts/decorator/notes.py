import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('z27a-way-end','shared-exit-name','f010-left-as-is')]
for e in h:
    if e['id']=='exit-names-place': e['text']="The two Alzadaal Undersea Ruins names stand on the open sea south of the island, with long arrows: the land round the tunnels has no room. The names of the four ways to Arrapago Reef stay in labels.json for mapgen, which draws signs in their place (E-12)."
    if e['id']=='bushes': e['text']="By the remark bushes-not-hills all hills and both mountains are gone, also mountain-1 and mountain-2, which F009 had asked for: the remark goes before the finding. 82 bushes stand in clumps where the game map draws its clusters. Four clusters are moved or left out: those at 925,845 and 865-920,815 are one clump east of the tunnel of z27g; those at 920,910 and 1225,1008 have no bushes of their own. For the signs (F013) the clump at 890-948, 934-1015 stands up to about 30 px west of the game map's cluster, and bush-11 is a small bush now."
h+=[{"id":"signs-not-in-preview","for":["reviewer"],"text":"The decorator's preview draws no signs: it still shows the Arrapago Reef names and arrows. There the name of z27a lies on Aht Urhgan Whitegate and the arrow of z27e touches bush-10. On the finished map the signs take their place. The bushes were set clear of the signs by the positions in F012 to F014, not by sight; please check them on the finished map.","applies_to":{"box":[790,780,1350,1110]}},
{"id":"portal-name","for":["reviewer","cartographer"],"text":"Aht Urhgan Whitegate (portal.whitegate, type door) is written by hand from the brief's exit at 1188,1121. If mapgen adds a label teleport. for the same portal, mine goes. Its dot stands on the floor west of the tent, as the portal's place is not exact and the tent stands on it.","applies_to":{"box":[1105,983,1233,1125]}}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=[{"id":"F012","reply":"fixed","text":"Both shapes are out of decor.svg. The labels of the four ways stay as they were.","changed":["exit-arrow-z27c","exit-arrow-z27c-head"]},
{"id":"F015","reply":"fixed","text":"Aht Urhgan Whitegate stands in the type door on two lines at 1108 to 1230, 985 to 1040, with a straight leader to a dot on the floor of the hollow at 1165,1101, west of the tent. labels.json had no teleport. label. bush-20 moved 3 px west, bush-21 and bush-22 6 px east, so that the leader runs clear between them. Tent, wall and floor are unchanged. The decorator's preview still draws the name of z27a over it.","changed":["portal.whitegate","bush-20","bush-21","bush-22"]},
{"id":"F013","reply":"fixed","text":"The clump west of the sign 9 now ends at x 948, about 5 px before the number: bush-10 moved west and is 8 % smaller than the stencil, bush-11 is a small bush (rm-bush-3) in place of a large one, bush-9 moved 5 px west. bush-6 is 8 % smaller, its west tip about 5 px farther east; the inlet leaves no room to move it. bush-23 and bush-24 moved 8 px west. My preview draws no signs, so I went by the positions in your finding: please check the gaps on the finished map.","changed":["bush-6","bush-9","bush-10","bush-11","bush-23","bush-24"]}]
json.dump(r,open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 79/2, r0

The map is ready for its entrance signs, and the runic portal has its name.

- **F012**, done: the hand-drawn arrow of z27c is out.
- **F015**, done: Aht Urhgan Whitegate, small and pale, north of the hollow in I-9, with a leader. Three bushes moved 3 to 6 px to let the leader through.
- **F013**, done: the bushes by the signs 9, 3 and 5 moved or are smaller, a few px clear by the positions in the finding.
- **bushes-not-hills**, kept: still 82 bushes, in clumps where the game map draws its clusters. The one by the sign 9 stands up to about 30 px farther west.
- **g9-drop-arrow**, kept: one-way-3 has its middle at px x 928, unchanged.

## Unsure

- My preview draws no signs, so I have not seen the gaps between bushes and signs. They need a look on the finished map.
- If the sign 3 moves to the end of its way at 911,834 (F014, compose), bush-7 and perhaps bush-8 have to make way. I left them.
- The place of the runic portal is not exact in the data; the leader's dot stands on the hollow's floor beside the tent.
- The drops in F-6 and F-7 are judged from the heights; I know of no test of them in the game.
""")
