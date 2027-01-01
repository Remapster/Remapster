import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket asks for: nobody leaves from the teleport in H-11, so it has no name, and the handoff says so. The palm bridges, crowns, boat band, pond and open river ends are all still there. Nothing new was found."
d['remarks']={"decorator:ticket-2026-12-31":"followed","decorator:teleport-name":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## What I am unsure of')
head='''# Review r0 of map 262/0, Foret de Hennetiel (regeneration ticket #1737, 2027-01-01)

The map has what was asked for. No new finding, and nothing is open.

- **ticket-2026-12-31 and teleport-name (decorator): followed.** H-11 has no name at the teleport, (1037,1369). The brief's table of exits marks it "people only arrive here", Akaden's word in teleport-name says the same, and N-02 gives places of arrival no name. The decorator's handoff teleport-arrival-h11 says why.
- **What changed in this run.** `drawing.svg`, `decor.svg` and `labels.json` are the same files as in the last review (same hashes). Only `map.svg` was made again. I looked at all 57 cells in it and saw nothing lost: the ten palm bridges with their crowns, the boat band, the pond in F-12 and the five open river ends are there.

'''
r=head+r[i:]
r=r.replace('## What I am unsure of\n\n','''## What I am unsure of

- **The teleport in H-11.** That people only arrive there rests on the exits table and on Akaden's word. `features.geojson` has only a marker with the zone, set by hand, and no direction. No picture shows it either way.
''',1)
r=r.replace('In the 3D view the one at','In the last review the 3D view showed the one at',1).replace('(1004,1130) is a flat patch','(1004,1130) as a flat patch',1).replace('(799,793) a shallow strip','(799,793) as a shallow strip',1)
r=r.replace('I saw (1100,1290) and (1036,1374) in the texture only, where they look the same, and did not check the others one by one.','(1100,1290) and (1036,1374) were seen in the texture only, where they look the same; the others were not checked one by one. I did not look at them again.',1)
r=r.replace('Walked on the picture alone, at zoom 2.','Walked again on the new picture alone, at zoom 2. No route changed.',1)
r=r.replace('I tested all 149 lines against the drawn floor by script.','Not run again, as the drawing is the same. The last review tested all 149 lines against the drawn floor by script.',1)
r=r.replace('I read only the tallest forty of 976, not the whole list.','976 are listed. I read only the tallest 26 this time, the last review the tallest forty; nobody read the whole list.',1)
open('out/report.md','w').write(r)
