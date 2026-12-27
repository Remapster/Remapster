import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the whole cave as the game map has it, with the true shapes of the data: all ways are open, both passages to map 174/2 run on and fade out, and the pit in the north-east is there. No finding. The drops that the check lists are low, broken rock shelves and two walkable rock mounds, and are rightly left out."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 174/16 (Kuftal Tunnel)

No finding. All 22 cells were looked at; lint, reach, doors, labels, leaders and decor-check report nothing.

## Unsure

- **Tone by height.** The floor runs from about -31 to +2 yalm: the west tunnel climbs about 20 yalm, and the north hall lies about 10 yalm under the south hall. All of it has the same tone in the finished map, because mapgen spreads the tone over at least 120 yalm. I read H-01 ("a map with little height hardly changes colour") as meaning this, against H-02 (a long ramp goes from shade to shade). If the editors want the levels to show, the cartographer can try other heights with `mg tone`.
- **The pit (I-6).** The shaft goes down to about -39 yalm and ends in black. The 3D view of the whole zone shows no floor under it, so it is drawn as a pit (W-12). If players can drop in and come out elsewhere, it should be a hole (W-11); the data does not say.
- **Drops.** The check lists 33 drops of up to 1.6 yalm beside walked floor. Those on the ramps are short, broken rock shelves. The two rock mounds in the south hall, at (1024, 1036) and (1216, 1010), are 3 to 4 yalm high and steep, but the data counts them as walked floor and the game map does not show them. I agree with leaving all of these out.
""")
