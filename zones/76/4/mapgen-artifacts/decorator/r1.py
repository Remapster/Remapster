import json
p='out/handoff.json'
d=[e for e in json.load(open(p)) if e['id']!='wall-joint-centre']
open(p,'w').write('[\n '+',\n '.join(json.dumps(e) for e in d)+'\n]\n')
r=open('out/report.md').read()
r=r.replace("(Silver Sea Remnants), r0\n\nThere were no remarks and no findings to answer.\n","""(Silver Sea Remnants), r1

There were no remarks and no findings to answer, in r0 or r1.

## Changed in r1
- The cartographer drew the doorways as short necks and joined the north wall of the centre hall. None of the decor touches a changed line, so `decor.svg` and `labels.json` are as in r0.
- The handoff entry about that north wall is gone, as it is fixed.
""")
open('out/report.md','w').write(r)
