import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='outer-rakaznar-label':
        e['applies_to']['box']=[160,1010,480,1180]
        e['text']="Settled by the remark outer-rakaznar-exit-place: name and arrow of Outer Ra'Kaznar now stand at the carved front in D-8. The arrow starts just past the end of the short way (floor-21) and points along it, south-west (142 degrees). The game's own marker is still at (429,993), but nothing is drawn there any more: this is meant. The game map prints no name for this exit."
    if e['id']=='one-way-along-tunnels':
        e['text']=e['text'].replace(" The light glow is wider than that and still reaches the side walls in places."," The narrow light glow just touches a side wall in a few places.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
