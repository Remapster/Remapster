import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='pale-patch']
h.append({"id":"pale-patch","for":["surveyor","reviewer"],"applies_to":{"box":[944,864,984,900]},"text":"The preview shades a pale, blocky patch in the north round chamber, as if the floor were higher there. The drawing has one plain floor; the texture map shows fallen trunks or roots at that spot, which probably still count in the heights compose shades from. It was there before this round's changes."})
json.dump(h,open(p,'w'),indent=2)
r=open('out/report.md').read()
r+="- The preview shows a pale patch in the north round chamber, round (962,882). It comes from the shading, not from the drawing, probably from trunks or roots left in the height data. Handed on to the surveyor.\n"
open('out/report.md','w').write(r)
