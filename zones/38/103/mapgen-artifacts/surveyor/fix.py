import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='small-ruins':
        e['text']=e['text'].replace(' Four memory receptacles in the brief stand at or near them.','')
d.append({"id":"markers-off-floor","for":["cartographer","decorator","reviewer"],"text":"The four memory receptacles and the chest in the brief have positions where this map has no floor: in map units (242.5,372.8), (182.8,232.3), (162.8,152.5), (303.5,92.8) and (322.3,232.3). Each lies beside a ground, not at its small ruin. Their positions look wrong, or are not meant for this map: draw no floor to hold them until that is settled."})
json.dump(d,open(p,'w'),indent=1)
r='out/report.md'; s=open(r).read()
s+="- The four memory receptacles and the chest in the brief lie off the floor of this map, beside the grounds. I do not know why. Their positions should be checked; I added no floor for them.\n"
open(r,'w').write(s)
