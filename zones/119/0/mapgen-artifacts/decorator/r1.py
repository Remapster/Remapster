import json
H=json.load(open('out/handoff.json'))
H=[h for h in H if h['id'] not in('ledge-beside-spine','ledge-under-spine-road')]
json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
s=s.replace('map 119/0','map 119/0').replace(', r0\n',', r1\n',1)
s=s.replace("No remarks and no findings came with this round.","""No remarks and no findings for the decorator came with r0 or r1.

## Round r1
The cartographer moved two ledges under Drogaroga's Spine and took out the road bank it crosses (F001, F003). In the preview the outline of the Spine is now one clean line, and the dark patch north of it (F002) no longer shows. Decor and labels did not need a change and are as in r0; the two handoffs about these ledges are taken out.""")
s=s.replace("- Two ledges run right along the upper edge of the Spine and look like a doubled line (handoff `ledge-beside-spine`).\n","")
open('out/report.md','w').write(s)
print([h['id'] for h in H]);print(s)
