import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and reads well. Harbor Way now has the region type and is as strong as Rye Bridge; the ticket and F015 are done. North Gate and Drawbridge keep the door type because nothing larger fits. No new finding."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F015","status":"fixed","why":"street.harbor-way has the type region at (864, 785); at zoom 6 it stands clear of both street edges, the agency's porch and the low steps, at least 3.6 px by svgq.py labels"}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r0, Port Bastok (236/0)

All 55 cells looked at. No new finding. F015 is fixed and the remark ticket-2026-12-31 is followed: Harbor Way has the type region, at (864, 785), and is clear of every line. Nothing sends the map back.

North Gate and Drawbridge keep the type door. I tried region on both: Drawbridge crosses the bridge's east wall and both deck lines, and North Gate found no free place between the passage, the land edge and the line south of it.

"""+r[i:]
a=r.index('- **Drawbridge.**'); b=r.index('- **Loading platform')
r=r[:a]+"""- **Drawbridge and North Gate.** They are now the two faintest names on the map. N-03 says a bridge never takes the type of a door, but the ticket leaves them where no larger type fits, and none does. A larger Drawbridge would have to stand beside the bridge, on the water; that is for the editors to decide.
"""+r[b:]
open('out/report.md','w').write(r)
