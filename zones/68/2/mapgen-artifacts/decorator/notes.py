import json
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='pillars-left-out']
h.append({"id":"round-chamber-dry","for":["reviewer"],"text":"The mossy round chamber has no water, though the data flags some: the surveyor found plain ground there, and the game map shows none.","applies_to":{"box":[732,988,804,1060]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("# Decorator, map 68/2, round r0\n\nThere were no remarks and no findings.\n","""# Decorator, map 68/2, round r1

There were no remarks and no findings.

## Changed in r1
- The cartographer added ten pillars and two banks in the eastern halls. The one-way arrow at the round east chamber ran through two of the pillars, so it is turned to pass below them. Nothing else of the decor or the labels was touched by the change.
- The two banks get no arrow: people walk up beside them.
""")
s=s.replace("- The stone pillars in the eastern chambers: the game map shows none.\n","")
open(p,'w').write(s)
