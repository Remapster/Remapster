import json
p='out/handoff.json'; d=json.load(open(p))
e=[x for x in d if x['id']=='hall-objects-left-out'][0]
e['text']="The two sheds, the wooden tower and the loose boulders in the hall are left out: the game map draws none of them. The climb in the north tunnel shows no treads in the texture, so it is a slope without stair lines."
d.append({"id":"terrace-no-arrow","for":["reviewer"],"text":"The terrace in the south of the hall has no one-way arrow, on purpose: its ledge runs from wall to wall and people cannot get up there, so nobody comes down over it either.","applies_to":{"box":[980,1048,1016,1066]}})
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("# Decorator, map 93/12, round r0","# Decorator, map 93/12, round r1")
s=s.replace("There were no remarks and no findings.","There were no remarks and no findings for the decorator, in r0 or r1.\n\nRound r1: the cartographer ran the ledge of the south terrace on to the wall in the west. The decor and labels need no change. My r0 note that the ground climbs to the terrace was wrong and is corrected here and in the handoff. The terrace gets no one-way arrow, as people cannot get up there.")
s=s.replace("- Stairs: none. The climbs in the north tunnel and to the south bay show no treads.","- Stairs: none. The climb in the north tunnel shows no treads.")
open(p,'w').write(s)
