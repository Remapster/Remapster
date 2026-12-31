import json
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='one-tone']
for e in h:
    if e['id']=='bank-ledges':
        e['text']="The two banks in the big hall have two ledges each: ledge-2 and ledge-3 at the outer foot, ledge-5 and ledge-6 at the upper step inside them (remark bank-upper-step). These four and ledge-4, by the way to 68/2, end in the open on purpose: people walk up round that end, so no red arrow is needed there."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
p='out/report.md';s=open(p).read()
s=s.replace("# Aydeewa Subterrane, map 68/7, r2\n\nThere were no remarks. In r2:","""# Aydeewa Subterrane, map 68/7

This run, r0:

- Remark bank-upper-step, done: ledge-5 (J-6) and ledge-6 (K-6) follow the upper step of the two banks by the points of the remark. One point differs: ledge-6 starts at (1377, 848) instead of (1376, 848), so that it meets the wall. On the height map the step is about 1.7 to 2 yalms high at the two places measured across its steep part, and it runs out towards the open ends. The lower ledges are unchanged.
- Nothing else in the drawing changed.
- The handoff one-tone is gone: the preview now shades the floor in several tones, the western tunnels lighter than the hall.

The last run, r2:""")
s=s.replace("In r1:","The last run, r1:")
s=s.replace("- F001, not solved, for compose: the floor has","- F001, not solved then, for compose: the floor had").replace("because compose gives connected floor one tone","because compose gave connected floor one tone")
s=s.replace(", whose front is mostly a gentle slope, and a second line at the upper step of the two banks in the hall.",", whose front is mostly a gentle slope.").replace("the roots and wall folds, a ledge at","the roots and wall folds, and a ledge at")
i=s.index("- Whether the upper step");s=s[:i]+"- The shelf in the small cave (H-8): I did not measure it again in this run. The brief lists a steep face of 2.5 yalms there, the last run found it steep only at its two ends.\n"
open(p,'w').write(s)
