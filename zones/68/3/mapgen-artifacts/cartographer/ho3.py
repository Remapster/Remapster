import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pale-patch': e['text']="The preview shades a pale, blocky patch in the north round chamber, as if the floor were higher there. The drawing has one plain floor. The height map has no value at the six points I measured in the chamber, (940,900) to (980,910), in any trim; that may be the cause, but I have not proved it. It was there before this round's changes."
json.dump(h,open(p,'w'),indent=2)
r=open('out/report.md').read()
a="probably from trunks or roots left in the height data."; assert a in r
open('out/report.md','w').write(r.replace(a,"perhaps because the height map has no values in that chamber (none at six points measured); the cause is not proved."))
