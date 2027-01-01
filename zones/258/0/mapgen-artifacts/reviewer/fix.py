import json
p='out/report.md'; L=open(p).read().split('\n')
for i,l in enumerate(L):
    if l.startswith('- Exit 1472,620'):
        L[i]="- Exit 1472,620 (L-5) to exit 1712,1260 (M-10), by M-5, M-6, M-7, L-7, L-8, L-9, M-9: open. The other way on from M-7, by M-8 to N-8, crosses over the lower way at 1784,1004 and ends at the closed gate 1848,1004; the lower way runs south to N-9 and M-9. The bridge reads as one."
open(p,'w').write('\n'.join(L))
d=json.load(open('out/review-delta.json')); print(len(d['coverage']),d['changes'],d['remarks'],d['new'])
