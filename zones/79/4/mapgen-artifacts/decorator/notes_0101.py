import json
p='out/report.md'; r=open(p).read()
i=r.index("Two remarks, bushes-not-hills"); j=r.index("**bushes-not-hills: done.**")
r='''# Decorator, map 79/4, round r0

No open findings. This round changed nothing in decor.svg or labels.json: the files from master already hold what the remarks ask for. The preview was made and checked again.

**h8-north-drop-arrow: kept as it is.** one-way-2 crosses ledge-6 at (962, 968) and points south, size 0.4, from the way in the north down into the hollow. In the preview it has floor free on both sides. stops.geojson has a drop there too, 2.1 yalm down to the south-west. The remark goes before what F004 says of ledge-6.

**F004, settled earlier:** one-way-1 on ledge-3 at (1058, 984), pointing north, is unchanged.

'''+r[j:]
a=r[r.index("- Of the inner ledges only ledge-3"):]
r=r.replace(a,"- stops.geojson marks a way back (`way_back`) for both drops; for ledge-6 the remark says it is about 500 yalms, round by the north. The drop itself was measured in the data, not tried in the game.\n")
open(p,'w').write(r)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='ledge-6-arrow']
h.append({"id":"ledge-6-arrow","for":["reviewer"],"applies_to":{"box":[936,948,990,1000]},"text":"The red arrow one-way-2 on ledge-6 at (962, 968), pointing south, is meant: the remark h8-north-drop-arrow asks to keep it. It goes before the sentence in F004 that ledge-6 needs none."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
