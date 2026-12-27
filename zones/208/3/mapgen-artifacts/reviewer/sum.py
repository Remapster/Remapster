import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All six findings of the zone review are fixed. The cave now has its sand pit with a ledge at the rim, plain floor over the trap floor and two rock outlines; the caved-in end is natural floor and both ways past the exits are solid. Nothing new found."
why={
"F001":"wall-t359fa is gone and floor-17 runs on over the trap floor (R-07); wall-20 and wall-21 meet in the tunnel's round end, dashed under the pit",
"F002":"ledge-25 and ledge-26 stand on the rim, where the heights fall 2 to 3 yalms within 1 to 2 yalms, and both join the cave's wall. The gap in the west is at the gentler part. In the south and east the slope runs up to the cave's wall itself, so ending at (1368, 781) is right",
"F003":"both rock stencils are gone and nothing is left in their place but the outlines",
"F004":"wall-23 and wall-24 are closed natural outlines on the rocks as the texture shows them, with no floor inside and no hole mark",
"F005":"floor-22 is natural floor west of x 563, where the texture changes, and wall-3 is uneven from the same point and joins the built walls",
"F006":"the walls past z5s4 and z5se are solid and fade out, in J-9 and in M-4"}
d['changes']=[{"id":k,"status":"fixed","why":v} for k,v in why.items()]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
