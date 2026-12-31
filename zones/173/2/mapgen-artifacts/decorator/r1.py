import json
ids=["drop-shelf","drop-gallery-nw","drop-gallery-ne","drop-gallery-s"]
def w(p,o): open(p,'w').write(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
w('out/replies.json',[{"id":"F009","reply":"fixed","text":"One rm-one-way on each of the four ledges, tail on the upper floor and head in the hall: north shelf (1536, 935), north gallery west of the bridge (1020, 1056) and east of it (1145, 1056), south gallery (1022, 1121). Each is at 0.42 of its size, so its tail reaches about 7 px onto the upper floor and the rest stays free. The bridge has none, and the ledge lines are untouched.","changed":ids}])
h=json.load(open('out/handoff.json'))
h.append({"id":"decor-drops","for":["reviewer"],"applies_to":{"box":[1010,1040,1155,1132]},"text":"The galleries and the north shelf (1536, 935) have one small red arrow for each ledge (E-09, finding F009). The sides of the rock bridge are drops too, but have none of their own, as the finding says."})
w('out/handoff.json',h)
p='out/report.md'; s=open(p).read()
s=s.replace("# Decorator, 173/2, round 0\n","# Decorator, 173/2, rounds 0 and 1\n\nRound 1, finding F009: done. Four small red arrows, one on each ledge people can only drop down: the north shelf, the north gallery on both sides of the bridge, and the south gallery.\n\nRound 0:\n",1)
s=s[:s.index('- The drops from the galleries')]
open(p,'w').write(s)
