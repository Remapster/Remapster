import json
p='out/handoff.json';d=json.load(open(p))
for x in d:
    if x['id']=='pillars':
        x['id']='pits'
        x['text']="The black or dark patches in the halls and round caves are pits, open clefts in the floor, not pillars and not walls. Those measured at (217,231) and (279,229) map units go down about 3 yalms. The walkable floor leaves them out as holes, and the wall lines run round them: they are drops down, not rock standing up. The small water areas the brief lists at (849,860), (864,908) and (1112,906) px are at such pits; no water shows there in the texture. The ones at (850,1052), (1210,984), (1082,926), (1060,706) and (1090,655) px: (1210,984) is a pool (see pools), the others were not looked at one by one."
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace("- Some of the small water areas in the brief look like cut pillars; not every one was checked.","- The dark patches in the halls are pits in the floor, about 3 yalms deep at the two measured. Some of the small water areas in the brief are at such pits and show no water; not every one was checked. How to draw the pits is for the cartographer and the reviewer.")
open(p,'w').write(s)
