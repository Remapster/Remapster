import json
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"north-way-tone-edge","for":["reviewer","cartographer"],"applies_to":{"box":[1046,966,1068,980]},
"text":"In the preview at zoom 10 the floor tone of the north way changes along a faint straight line at about y 973. Nothing in decor.svg lies there, and I did not look for the cause. It hardly shows at zoom 4."})
json.dump(d,open(p,'w'),indent=2)
open('out/report.md','a').write("- A faint straight edge in the floor tone crosses the north way at about y 973. It is not from the decor; it is in the handoff as `north-way-tone-edge`.\n")
