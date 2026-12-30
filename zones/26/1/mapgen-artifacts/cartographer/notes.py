import json
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='southwest-way'][0]
e['meant']=True
e['text']="Two wooden gates stand shut across the mouth of the southwest way (remark southwest-gate-shut): one straight built line, wall-22, closes it. The way behind is a part nobody can reach (F-03), so its sides, wall-23 and wall-24, are pale, and svgq reach reports it as an island. The brief lists no exit there: it needs no label and no arrow."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a="- Where the southwest way leads: the brief lists no exit there.\n"; assert a in s
s=s.replace(a,"")
s=s.rstrip()+"""

# Regeneration run of 2026-12-30, r0

- Remark southwest-gate-shut, done: a straight built wall line (wall-22) from (939,1094) to (954,1108) closes the southwest way at its shut gate. It joins the ring's walls at both ends. The way's two sides are split off there as wall-23 and wall-24 and marked as unreached, so they are pale. Its floor is unchanged.
- I looked at the gate in 3D: two shut wooden gates across the whole mouth, as the remark says. The game map has a line there too.
- Nothing else changed. No findings were open.

## Unsure
- Behind the gate the way still fades out with dashed sides, as its floor was to stay as it is. E-01 would close ground that ends without an exit with a wall line; the game map lets it fade.
"""
open(p,'w').write(s)
