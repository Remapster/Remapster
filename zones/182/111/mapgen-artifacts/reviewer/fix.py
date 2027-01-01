p='out/report.md'; L=open(p).read().split('\n')
o=[]
for l in L:
    if l.startswith('- drops: '): l="- drops: only two spots listed, 1.3 yalm each, at the fountain, (876, 1254) and (794, 1336): the rim of the basin itself, which is drawn as a landmark. The large drops of `stops.geojson` start or end on the invisible sheets below the terraces (looked at in the review of 2026-12-31)."
    if l.startswith('- drops also'): continue
    o.append(l)
open(p,'w').write('\n'.join(o))
