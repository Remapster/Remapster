import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The sunken ways are green now, inside the banks and with the bridges, ramps, islands and high ground left free, so high and low ground read apart at once. All ways are still open. Three low blemishes are left, all at the west exit."
d['remarks']={"decorator:green-mud":"followed"}
d['new']=[{"role":"compose","cell":"E-7/a1","box":[590,858,600,874],"ids":["mud.north-west-ways"],"severity":"low","category":"design",
"title":"The green mud ends in a straight upright edge at the west exit",
"text":"mud.north-west-ways stops at x 592 with a hard upright edge, at full strength, while the floor and the banks beside it fade out over the next 8 px or so. The decorator's handoff green-mud-drawn says it ends there because compose does not fade it. E-02 asks for all of the way past an exit to fade at the open end, and the game map draws the green on to about x 576. Right: compose fades the mud together with the floor past the exit; the decorator can then draw it on to x 576. Also in: E-7/a2."}]
d['changes']=[
{"id":"F005","status":"open","why":"Still there at zoom 16: a strip 1 px wide and about 5 px long above the wall at x 608, y 766 to 771, and a thinner point below the wall at y 957 to 962; lint names the north one. The cartographer did not run since it was raised."},
{"id":"F006","status":"open","why":"Still there, fainter: the edge at about x 608 to 610 shows through the green and on the ground beside both banks. It is seen only close up."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 92/1, Beadeaux [S]

The remark green-mud is followed: the sunken ways are green, inside the banks, and the bridges, ramps, islands and high ground are free of it. All 44 cells were looked at. Reach finds every way open.

Three low findings are left, all at the west exit: the sliver of floor (F005, cartographer), the faint seam (F006, compose), and a new one: the green ends in a hard upright edge where the floor beside it fades (compose).

## Unsure

- The hard edge of the green depends on whether compose can fade a shape on decorations. If it is not to, an editor may accept the edge.
- A bare strip of about 1 to 2 px stays between the green and the banks. The remark asks for the fill just inside the banks, so I raised nothing.
- I did not open map 147/1 beside this one: it is not in the sandbox. I judged the green by the remark's words and the game map.
- lint still lists the two dashed ends of the north-east covered way as loose. They are meant: the way fades out there.
- The drops check lists many spots with no line. I took the tallest for the rocks, trees and huts that the cartographer's handoff leaves out, and did not check each one.
""")
