import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='one-way-terraces')
e['text']=("Settled by the remark no-drop-arrows: nobody drops from the two southern halls to their terraces, and nobody gets up. "
"The tester tried it in the game client on 2026-12-29: the raised kerb on the edge stopped every line, 0 of 3 at each arrow, 0 of 12 in all. "
"The map has no red one-way arrows there on purpose, on either side; F004, which asked for two of them, is withdrawn: do not ask for them again. "
"The ledge lines stay closed, as they are. The terraces have no floor and pale lines, which is right too (the cartographer's remark terraces-unreached). "
"74/7 was noted earlier as having the same ledge; the test and the remark are about 74/2 only, so 74/7 is not settled by them.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
