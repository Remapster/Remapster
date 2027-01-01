import re,json
ids=re.findall(r'id="(pillar-(?:g-3|i-5|l-8|i-11|g-13)-(?:nw|ne|sw|se))"',open('out/decor.svg').read())
assert len(ids)==20
json.dump([{"id":"F001","reply":"fixed","text":"All 20 pillars of G-3, I-5, L-8, I-11 and G-13 are drawn as the circle of the hall pillars (radius 5 px, dark outline, paper inside), without a base, at the places you gave. They lie on the rings of the texture map and height map.","changed":ids}],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
a="There was no feedback and no finding to answer.\n"
assert a in t
t=t.replace(a,"""This run is for the regeneration ticket. The drawing of the last run stays; only the pillars below are new.

- ticket-2026-12-31 and F001: done. The four round pillars of G-3, I-5, L-8, I-11 and G-13 (20 in all) are drawn like the hall pillars, without a base. Each was checked against the texture map and the height map.
""")
b="- K-7 and K-9:"
t=t.replace(b,"- G-3, I-5, L-8, I-11 and G-13: four round pillars each, the same circle as in the halls.\n"+b,1)
open(p,'w').write(t)
