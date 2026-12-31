import json
H=json.load(open('out/handoff.json'))
H.append({"id":"narrow-mouths","for":["reviewer"],"text":"C-7 (364, 874) and K-9 (1422, 1172): the mouths of the two tunnels are only about 4 px wide, so reach names them. They are open, and as on the approved original; I left them.","applies_to":{"box":[355,864,375,886]}})
json.dump(H,open('out/handoff.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("\n## Checks","- **Two narrow tunnel mouths**, at C-7 (364,874) and K-9 (1422,1172). They are about 4 px wide and nearly close when the lines are drawn. They are as on the approved original, so I left them.\n\n## Checks",1).replace("on it.\n\n- **Two","on it.\n- **Two").replace("in the game.\n\n- **Two","in the game.\n- **Two")
open(p,'w').write(s)
