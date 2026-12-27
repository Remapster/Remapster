import json
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='closed-ends': h['text']="These corridor ends are dead ends, each closed by a wall (seen in 3D with the whole zone): (237, 184), (296, 205), (232, 221), (232, 275), (200, 269), (189, 280), (211, 280), (208, 200). No passage, so draw the wall across."
json.dump(H,open('out/handoff.json','w'),indent=1)
s=open('out/report.md').read()
i=s.index("- Not every dead end"); open('out/report.md','w').write(s[:i])
