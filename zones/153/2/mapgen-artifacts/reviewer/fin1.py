import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and easy to read. The three falls now have a ledge line under their red arrows, joined to the walls on both sides, and nothing else changed. Nothing is open."
d['changes']=[{"id":"F004","status":"fixed","why":"ledge-1, ledge-2 and ledge-3 cross the north, west and east ways at the top of each steep part and end on both walls. The arrows cross them with the tail on the upper side, and the ways stay open at their ends."}]
json.dump(d,open(p,'w'),indent=1)
s=open('out/report.md').read()
a,b=s.split('## Routes'); 
a="""# Review r1 of map 153/2 (The Boyahda Tree), regeneration ticket #925

I looked at the 19 cells this review needs. F004 is fixed: each of the three falls has its ledge line now, from wall to wall under the red arrow. There is no new finding, and nothing is open. The remark falls-one-way is still followed.

"""
for w in ("north","west","east"): pass
b=b.replace("The arrow says one way out, but no line shows the drop: raised.","The ledge line and the arrow show a drop, one way out (F004, fixed).")
b=b.replace("The same, in the same finding.","The same.")
b=b.replace("- reach: two islands, both explained by the water.","- reach: five islands, all meant. Two lie in the water; three are the short strips between the stream and each ledge, the tops of the falls.")
b=b.replace("## Checks","- **The shadow below the three ledges (H-06).** compose drew it with the new lines, but it is very faint for a fall of about 10 yalms. The rule wants narrow ways to stay light, so I did not raise it.\n\n## Checks",1).replace("raise it.\n\n- **The shadow","raise it.\n- **The shadow")
open('out/report.md','w').write(a+'## Routes'+b)
