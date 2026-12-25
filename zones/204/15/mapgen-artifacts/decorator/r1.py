import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if not e['id'].startswith('basin-floor-hides')]
json.dump(h,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo feedback and no findings were open.","round r1\n\nNo feedback and no findings were open for the decorator.\n\n## This round\nThe cartographer took away the floor in the three basins, so the green water now shows in the preview. Nothing in the decor or the labels had to change. The three handoff entries about that floor are gone; the other two still hold.")
a=r.index('## Not finished'); b=r.index('## Unsure'); r=r[:a]+r[b:]
open('out/report.md','w').write(r)
