import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["J-10"]="the passage to 151/5 is open and fades out, unchanged; clean"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
a=t.index("# Review"); b=t.index("## Routes")
t="""# Review r1, map 151/15 (ticket #1815)

The map has what the ticket asks for. The one-way arrow in the east corridor of the ring (I-9) has 0.3 of its size, in the same place and direction: it stands clear of both walls, and the ledge shows on both sides of its shaft. F003 is fixed, F002 was fixed in r0. Nothing else changed on the map, and there is no new finding.

"""+t[b:]
o="Raised: the arrow is too large for the corridor."
assert o in t
t=t.replace(o,"Walked again in r1: the arrow and the ledge read clearly (F003 fixed).")
open(p,'w').write(t)
