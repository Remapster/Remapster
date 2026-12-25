import json
r=json.load(open('out/replies.json'))
r[0]["text"]="Both ways now run 32 px past the passage: floor-2 to x 800, floor-5 to x 992. In the preview their sides go on, dashed, and fade out with the floor. I set data-covered=\"yes\" on both, because a rock roof lies over both ways and compose judged them differently (west covered, south not). It also matches the 99/4 side as you describe it. floor-5 is not longer because the way meets a wall at about x 986 and turns north there."
json.dump(r,open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h[-1]["text"]="The ways past both passages (to 99/4 here, to 99/2 at (816, 1120)) are set as covered by hand, so their sides are dashed: a rock roof lies over both. The one to 99/4 ends at x 992 on purpose, because the way meets a wall at about x 986 and turns north."
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("The preview shows the walls going on beside it and all of it fading out.","The preview shows its sides going on, dashed, and all of it fading out. Both are set as covered by hand (`data-covered`), because a rock roof lies over both and compose judged only the west one so.")
s=s[:s.index("- The sides past both passages are solid")]
s+="- The whole map lies under a roof, and its own corridors have solid walls. Only the ways past the passages are dashed, by E-02 and to match 99/4 as F001 describes it; I cannot see 99/4's drawing from here.\n"
open(p,'w').write(s)
