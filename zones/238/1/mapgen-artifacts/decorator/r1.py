import json
ids=["guild.west","guild.east","tavern","hostelry","catalyst-shop"]
json.dump([{"id":"F016","reply":"fixed","changed":ids,"text":"All five huts are now two straight sides and two true half circles, on the same angles and, to within 0.3 px, the same centres. They are at most 2.2 px longer and 0.4 px wider than before, so that the floor under them does not show at the edge. The landings, labels and leader dots are unchanged, and the walls and links still meet the huts. I cannot see 238/2 from here, so the match with its huts is by your description."}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"round-huts","for":["reviewer"],"applies_to":{"box":[536,1036,1062,1360]},"text":"The five huts have round ends (F016). Their points are in tenths of a px, not whole px (M-02), as rounding them put a kink where side and arc meet. The floors under them (floor-4, 9, 10, 14, 15) still have corners; these stay under the huts' lines. Optistery and Aurastery keep their cut corners: F016 does not name them."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace('round r0','round r1',1).replace('Nothing in decor.svg or labels.json was changed.','Nothing in decor.svg or labels.json was changed for them.').replace('No open findings; two remarks','Two remarks')
s=s.replace('\nKept from earlier runs:','\nIn r1:\n- F016: fixed. The two shops of the Culinarians\' Guild, Ensasa\'s Catalyst Shop, the tavern and the hostelry have smooth round ends in place of corners. Places and angles are the same; sizes differ by at most 2.2 px. Landings, labels and leader dots are unchanged.\n\nKept from earlier runs:',1)
s=s.rstrip()+"\n- Optistery and Aurastery still have cut corners, which now differ from the round huts. F016 does not name them, so they are left.\n- The match with the huts of 238/2 is by the finding's description, as that map is not in this folder.\n"
open(p,'w').write(s)
