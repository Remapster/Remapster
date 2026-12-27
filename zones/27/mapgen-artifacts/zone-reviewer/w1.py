import json
json.dump({"format":"remapster-review-delta/1",
"summary":"27/2 now shows its sunken channels and the steps into them as 27/1 does, so the tunnels of both maps look as if one hand drew them. The passages between 27/1 and 27/2 are as they were, lined up and open on both. Nothing new to raise.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"Every channel has a line along each long side, in the same class as on 27/1, and so have the edges of the four room beds and of the low part of the crossing. In the crops they lie where the texture shows the drop, are open where channels meet and at the steps, and the floor is whole."},
{"id":"F002","status":"fixed","why":"All five places have three thin lines across the climb, as wide as the way down, like those on 27/1. A sixth flight, in the room at M-5, is drawn the same way; the texture shows a step there."}]},
open('out/review-delta.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index('What I am unsure of:'); s="""# Zone review r1, zone 27

Both findings of r0 on 27/2 are fixed: the channels have their lines and the steps are drawn, as on 27/1. No new finding.

"""+s[i:]
j=s.index('- **The depth of the channels'); s=s[:j]+"""- **27/2, the bridges over the pits.** Since r0 the short lines that carried the bridges' kerbs on past the pits are gone (parapet-pit-hall-north, -south, -east). No reply mentions it, so it may not have been meant. The 3D view shows only a low kerb, for which the style guide asks no line, and the bridges still read well. No finding.
"""
open(p,'w').write(s)
