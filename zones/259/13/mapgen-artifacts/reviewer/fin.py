import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ten bars of the five gates are now paper with an outline, as the zone review asked, and every way between them is open. Nothing else on the map changed. One low finding stays open: the ends of the south footbridge are solid, those of its northern twin dashed."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"The cartographer has not run since: floor-32 and floor-33 still have solid sides past the side walls, floor-5 and floor-6 dashed ones. It is a blemish and misleads nobody."},
{"id":"F002","status":"fixed","why":"All ten bars named are rm-f-paper rm-s-building on landmarks, 39 by 8 px, one on each side of the way and centred on the end wall. The five ways are open, and the channel walls meet the bars without a gap."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r='out/report.md'; s=open(r).read()
i=s.index('## Unsure of')
s="""# Review of 259/13, Rala Waterways [U], after the zone review

The 30 cells asked for looked at. F002 is fixed: the gate bars have the drawing the zone review set. F001 (low) is still open, as the cartographer has not run: the ends of the south footbridge are solid, those of the north one dashed. No new finding.

I see only this map, so I checked the bars against the text of F002, not against the neighbouring maps.

"""+s[i:]
open(r,'w').write(s)
