import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='fort-gate-no-mark']
h.append({"id":"fort-gate-no-mark","for":["reviewer","editor"],"text":"Remark ticket-2026-12-31: door _2n0 at (1120, 568) has no gate mark (R-03). mg view from the south, the north and inside the arch shows an open stone arch over the road, with no gate leaf in it. The data does have a door there, 8 yalms wide and 5 high, across the whole way, and the view may leave out doors that move. So it is not proven that the gate stands open. Question for the editor: does it stand shut in the game, and does a player open it by examining it, or does it need something? If it stands shut, the mark is two lines across the 8 px way, 2.5 px apart, plain or golden yellow.","applies_to":{"box":[1108,560,1132,574]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
s=open('out/report.md').read()
i=s.index('## Remarks')
s='''# Report, West Sarutabaruta [S], round r0

One remark was new, and no finding was open. The map is unchanged: decor.svg and labels.json are as they came.

## The new remark

- **ticket-2026-12-31**, door _2n0 in I-4 (1120, 568): no gate mark drawn, because nothing here shows a shut gate. The 3D view from the south, the north and inside the gate shows an open stone arch over the road, with no gate leaf in it. This is no proof that the gate stands open: the data has a door of 8 by 5 yalms across the whole way, and the view may leave out doors that move. Someone has to look in the game. If it stands shut, R-03 wants two lines across the way, 2.5 px apart, as the way is only 8 px wide: plain if a player opens it by examining it, golden yellow between them if it needs something.

'''+s[i:].replace('## Remarks','## Earlier remarks, unchanged',1)
a='The heights across each ledge were measured again in this round and bear them out. The last column, the drops the simulated walker found, is from the last run:'
b="By the last run's check, people"
assert a in s and b in s
s=s.replace(a,'The heights and drops in this table were measured in earlier runs, not again in this round:').replace(b,"By an earlier run's check, people")
s=s.replace('## Unsure\n\n','## Unsure\n\n- Whether the gate to Fort Karugo-Narugo [S] stands shut in the game (see the new remark).\n')
open('out/report.md','w').write(s)
