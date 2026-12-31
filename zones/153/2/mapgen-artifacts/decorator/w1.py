import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='falls-ledge-line']
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("round r0 (regeneration)\n\n## This round\n","""round r1 (regeneration)

## Round r1

- The drawing has three new ledge lines at the falls (ledge-1, ledge-2, ledge-3; F004). Each red arrow crosses its line, with the tail on the upper side and the head on the lower floor. They fit as they stand, so neither the decor nor the label was changed.
- The question about these lines is out of the handoff, as they are drawn now.

## Round r0
""")
a=s.index("- The three falls have no ledge line"); s=s[:a]+s[s.index("\n",a)+1:]
open(p,'w').write(s)
