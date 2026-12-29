import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='one-way-terraces')
e['applies_to']={'box':[828,1184,1220,1240]}
e['text']=("Corrected by the remark no-drop-arrows: nobody drops from the two southern halls to their terraces, and nobody gets up. "
"The tester tried it in the game client on 2026-12-29: the raised kerb on the edge stopped every line, 0 of 3 at each arrow, 0 of 12 in all. "
"The four red one-way arrows, asked for in F004, are taken out on purpose: do not ask for them again. The ledge lines stay closed, as they are. "
"The cartographer's notes terrace-west and terrace-east still say that players can drop down; that no longer holds, though the terraces are still rightly cut off. "
"74/7 was noted earlier as having the same ledge; the test and the remark are about 74/2 only, so 74/7 is not settled by them.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
