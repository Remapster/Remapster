import json
ids=[f'ladder-platform-{i}' for i in range(1,6)]
json.dump([{"id":"F002","reply":"partly","text":"All five platforms have the ladder: mg view shows it on the outer edge beside each notch. Each is now drawn there, two rails and two rungs, rm-s-decoration on decorations, about 4 px wide and 8.5 px long between line centres, going out from the platform's edge onto the hall floor. Not checked: that style and size match ladder-platform on 164/2. That drawing is not in my sandbox. If they differ, send me its path and class and I will copy them.","changed":ids}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='deck-ladders']
h.append({"id":"deck-ladders","for":["reviewer"],"text":"The ladders on the five door decks (F002) are drawn by eye, without sight of ladder-platform on 164/2. Please compare the two. The game map draws no ladders. They are drawn wider than in the game, so that they can be read.","applies_to":{"box":[786,786,1262,1069]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('In r1 the'); b=s.index('## Drawn')
s=s[:a]+"In r2, F002 asked for the ladders of the door platforms. All five platforms have one in the game, and all five are now drawn. The rest is as in r0.\n\n"+s[b:]
s=s.replace("round r1","round r2").replace("There was no feedback and no finding to answer.","There was no feedback. One finding, F002, is answered in part.")
s=s.replace("three lines each.\n","three lines each.\n- The ladder up to each of the five door platforms, beside the notch: two rails and two rungs.\n",1)
i=s.index("- The five door decks are reached")
s=s[:i]+"- Whether the ladders match the one on 164/2 in style and size: that drawing is not in this sandbox.\n"
open(p,'w').write(s)
