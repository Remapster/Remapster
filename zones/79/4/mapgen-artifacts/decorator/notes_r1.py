import json
json.dump([{"id":"F004","reply":"fixed","text":"One red arrow, one-way-1, now crosses ledge-3 at (1058, 984) and points north to the lower floor. stops.geojson has the drop there as 2.2 yalm down to the north. It is 0.4 of the full size, so floor stays free on both sides. The ledge is unchanged.","changed":["one-way-1"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
r=r.replace("# Decorator, map 79/4, round r0\n","# Decorator, map 79/4, round r1\n\n**F004: fixed.** A small red arrow, one-way-1, crosses ledge-3 at (1058, 984) and points north, down to the lower floor. Nothing else changed in r1; what follows is from r0.\n",1)
a="- The inner ledges (1.1 to 2.5 yalm) have no one-way arrows: no data here says that people drop down them."
assert a in r
r=r.replace(a,"- Of the inner ledges only ledge-3 has a one-way arrow. ledge-6 is a drop in the data too, but has none: people walk round its open end close by (F004).")
open(p,'w').write(r)
