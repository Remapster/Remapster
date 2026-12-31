import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='ramp-end-sides']
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("- The inner sides of the two ramp ends look untidy; this is in the handoff for the cartographer.\n","")
r+="""
## Round r1

No findings for the decorator. The cartographer shortened the two ways past the ramp ends and gave the floor one even tone.

- The steps still end at the cut and lie on the new floor, so they stay as they were.
- All four half domes have the paper fill, as the cartographer asked. It now reaches right to the wall lines, because in the south-west dome a thin light rim of floor showed.
- The remark on untidy ramp ends is gone from the handoff: both are clean in the preview.
"""
open('out/report.md','w').write(r)
